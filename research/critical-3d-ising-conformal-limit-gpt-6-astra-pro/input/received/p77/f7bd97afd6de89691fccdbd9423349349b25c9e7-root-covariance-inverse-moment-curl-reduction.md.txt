# Root-covariance inverse moments and the constant-mark part of the original mass–curl remainder

Ising 3.3.9, 2026-10-12 UTC. Sole mathematical author: /root/repeated_sector_bounds. Candidate identity: **RNI-author-v1**. This is a new finite author manuscript, with **zero completed independent reviews at author freeze**. Root requested direct work on the two terms of MC8 together and later authorized completing the inverse-covariance sub-result after receiving its result summary. Root supplied no formula, proof step or repair for the result. No future reviewer has been preselected or consulted about its formation.

The result is a dimension-independent inverse-moment bound for a normalized root covariance under the **one original actual observation**. It pays a specified constant-matrix-mark part of MC8, relative to the original full Gram quantity, and leaves an exact remainder containing the variable matrix mark and all cross terms. It does **not** prove a general bound on the whole mass–curl remainder, the original joint Gram likelihood, or the moving fourth tensor. The original all-real-Schwartz, non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 1. Original finite model, current law and Gram normalization

Let \(\Lambda\) be a finite loopless graph with finite ferromagnetic pair couplings \(J_e\ge0\), zero field and free boundary. Keep
\[
 X=\sum_xw_x\sigma_x,\quad w_x\ge0,\quad
 G_{ij}=E_0\sigma_i\sigma_j,\quad F=Gw,\quad
 q_i\ge0,\quad q_iF_i\le w_i .
 \tag{RNI1}
\]
On the complete observation set \(I=\{i:q_i>0\}\), put \(s_i=\sqrt{q_i}\sigma_i\), \(A=\operatorname{Cov}_0(s)\), and assume explicitly \(0<\rho=\|A\|_{\rm op}\le1\). Source-free observed blocks are retained. An active root has \(f_k=\sqrt{q_k}F_k>0\). If there is no active root, the source tensor is zero; none of the normalized root quantities, \(T_0^{-1}\), or \(\Pi_0\) below is formed. The displayed scalar bounds have a continuous formal limit as \(\rho\downarrow0\), discussed in Section 4; this does not manufacture an active root at \(\rho=0\).

Use the RP/MC current law with normalized partition
\[
 Z_U(0)=2^{-|U|}\sum_{\sigma_U}
             \exp\!\left(\sum_{e\subset U}J_e\sigma_e\right).
\]
Here \(W_{xk}(C)\) sums the original two factorial current weights on the induced graph \(C\): sources \((\{x\}\triangle\{k\},\varnothing)\), complete union connected on all of \(C\), both marked endpoints retained, and weight \(\prod_eJ_e^{n_e}/n_e!\) for each current. A singleton is allowed. In particular \(x=k\) cancels parity but not the physical mark. For every active root,
\[
 Q_k(C)=\frac{\sum_xw_xW_{xk}(C)}{F_k}
       \left[\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)}\right]^2 .
 \tag{RNI2}
\]
This is precisely the inherited complete sourced-plus-vacuum probability. The endpoint mixture is not changed.

For \(z\in\mathbb R^I\), let \(h_i=\sqrt{q_i}z_i\), zero outside \(I\), and
\[
 \zeta_U(z)=E_{\mu_U}\exp\!\left(\sum_{i\in I\cap U}z_is_i\right),
 \qquad R_C(z)=\zeta_{\Lambda\setminus C}(z)/\zeta_\Lambda(z).
\]
All deleted means and covariances are extended by zero on \(C\). Write
\[
 m=E_hs,\quad \mathsf C=\operatorname{Cov}_h(s),\quad
 d_C=m-\widetilde E_{\Lambda\setminus C,h}s,\quad
 B_C=A-\widetilde{\operatorname{Cov}}_{\Lambda\setminus C,0}(s),\quad
 M_C=\sum_{i\in C\cap I}q_i,\quad \omega_C=M_C-\|d_C\|^2.
\]
The matrices \(B_C\) are fixed at zero field, symmetric and entrywise nonnegative. No individual PSD deletion order is assumed. Their diagonal is \(q_i\mathbf1_{\{i\in C\}}\).

The one actual experiment is \(O_t=ts+B_t^{\rm raw}\), where the raw Brownian motion is independent of the original spin sample. Its density for \(t>0\) and its innovation are
\[
 p_t(z)=\varphi_t(z)e^{-tq_\Sigma/2}\zeta_\Lambda(z),\qquad
 q_\Sigma=\sum_{i\in I}q_i,\qquad dO_t=m(O_t)\,dt+dW_t.
\]
There is no uniform hypothesis on \(q_\Sigma\). The actual expectation generator for a time-independent function is \(\mathscr L=\frac12\Delta+m\cdot\nabla\).

Keep the original quantities
\[
 \begin{split}
 U_k(z)&=E_{Q_k}[R_C(z)^2B_C],&
 \mathsf G_k(z)&=E_{Q_k}[R_C(z)^2B_C\omega_C(z)],\\
 T_0&=4\sum_k f_k^2\|E_{Q_k}B_C\|_{\rm HS}^2,&
 g_k(C,D)&=\langle B_C,B_D\rangle_{\rm HS},\\
 \Pi_0(k,C,D)&=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D),&
 \mathcal L(t)&=\frac4{T_0}\sum_k f_k^2E_{P_t}\|U_k\|_{\rm HS}^2 .
 \end{split}
 \tag{RNI3}
\]
Both components contain their root, so \(g_k(C,D)\ge q_k^2>0\), and \(T_0>0\) in the active case. Every index is an ordered physical label; repetitions are retained. Expanding RNI3 gives exactly \(E_{\Pi_0}E_{P_t}R_C^2R_D^2\), with each original component expectation inside the square. In particular its unnormalized pair density is
\[
 p_tR_C^2R_D^2
 =\varphi_te^{-tq_\Sigma/2}
       \zeta_{\Lambda\setminus C}^{\,2}
       \zeta_{\Lambda\setminus D}^{\,2}\zeta_\Lambda^{-3}
 =e^{-t(M_C+M_D)}(p^0_{C,t})^2(p^0_{D,t})^2p_t^{-3}.
 \tag{RNI4}
\]
Here \(p^0_{C,t}=\varphi_te^{-t(q_\Sigma-M_C)/2}\zeta_{\Lambda\setminus C}\) is the full-space deleted-signal output density. No such density replaces the actual law.

## 2. A normalized root response and its bounded actual drift

Define, on the same full observation space,
\[
 r_i(z)=\operatorname{Cov}_h(X,s_i),\qquad
 a_k(z)=\frac{r_k(z)}{f_k}=E_{Q_k}R_C(z)^2,\qquad
 \pi_{k,z}(C)=Q_k(C)R_C(z)^2/a_k(z).
 \tag{RNI5}
\]
The equality is the old RP root covariance representation. The notation \(\pi_{k,z}\) is only the exact normalization of this finite positive sum. It is not substituted for \(Q_k\), \(\Pi_0\), or the actual output law anywhere in RNI3–4. For each active root and every finite \(z\), \(a_k(z)>0\).

Finite ferromagnetic positive association and Ding–Song–Sun Corollary 1.3 give
\[
 0\le\operatorname{Cov}_h(\sigma_i,\sigma_j)\le G_{ij},
 \quad 0\le r_i(z)\le f_i,\quad
 0<a_k(z)\le1,\quad 0\preceq\mathsf C(z)\preceq\rho I .
 \tag{RNI6}
\]
The last inequality is an operator bound: for a signed vector \(v\),
\(v^T\mathsf C v\le |v|^TA|v|\le\rho\|v\|^2\).
It is not the stronger and unasserted Loewner inequality \(\mathsf C\preceq A\).

Put
\[
 \widehat d_k=E_{\pi_{k,z}}d_C,\qquad
 \gamma_k=E_{\pi_{k,z}}\omega_C
          =\frac{(\mathsf C(z)r(z))_k}{r_k(z)} .
\]
The equality for \(\gamma_k\) is the old scalar RP8 identity, divided by the strictly positive \(a_k\). The upper bound below uses the source adaptation in addition to its old nonnegative sign:
\[
 \boxed{\quad 0\le\gamma_k(z)\le1,\qquad
       \nabla\log a_k(z)=-2\widehat d_k(z),\qquad
       \mathscr La_k=-\gamma_ka_k .\quad}
 \tag{RNI7}
\]
Indeed, with \(c_i(z)=\operatorname{Cov}_h(X,\sigma_i)\), RNI1 and RNI6 imply
\[
 (\mathsf C r)_k
 =\sqrt{q_k}\sum_{i\in I}q_i
      \operatorname{Cov}_h(\sigma_k,\sigma_i)c_i
 \le\sqrt{q_k}\sum_{i\in I}w_i
      \operatorname{Cov}_h(\sigma_k,\sigma_i)
 \le r_k .
\]
The omitted unobserved source terms in the last sum are nonnegative. Thus the proof also covers a source with positive weights on zero-rate coordinates. The gradient follows by differentiating the exact sum in RNI5. Finally \(\mathscr LR_C^2=-R_C^2\omega_C\), the old GL/MC quotient-generator identity, gives the last equality. Nothing multiplies RP8 by a nonconstant \(B_C\).

## 3. The logarithmic curvature estimate

Set \(Y_k(z)=-\log a_k(z)\ge0\). The numerator
\[
 N_k(z)=\sum_C Q_k(C)\zeta_{\Lambda\setminus C}(z)^2,
 \qquad a_k(z)=N_k(z)/\zeta_\Lambda(z)^2
\]
is a positive finite mixture of moment-generating functions: conditional on \(C\), the vector in its exponential is the sum of two independent zero-field complement spin vectors, extended by zero on \(C\). This is only an algebraic way to see convexity of \(\log N_k\). Its mixture law is not used as the physical observation law.

Since \(\nabla^2\log N_k\succeq0\) and \(\nabla^2\log\zeta_\Lambda=\mathsf C\), RNI6 gives
\[
 \nabla^2\log a_k\succeq-2\rho I .
 \tag{RNI8}
\]
Let \(v=\nabla\log a_k(z)\). The global lower Hessian bound implies
\[
 \log a_k\!\left(z+\frac{v}{2\rho}\right)
 \ge\log a_k(z)+\frac{\|v\|^2}{4\rho}.
\]
The left side is at most zero by RNI6. Therefore
\[
 \boxed{\quad
 \|\nabla\log a_k(z)\|^2\le4\rho Y_k(z),
 \qquad \|\widehat d_k(z)\|^2\le\rho Y_k(z).\quad}
 \tag{RNI9}
\]
This uses a global maximum at zero, not monotonicity along an arbitrary signed field ray and not concavity of the root covariance.

## 4. Uniform inverse moments under the original actual output

Along the actual innovation, write \(a_k(t)=a_k(O_t)\), \(Y_k(t)=Y_k(O_t)\), and similarly for the coefficients. RNI7 and Itô give
\[
 da_k=-2a_k\widehat d_k\cdot dW_t-a_k\gamma_k\,dt,\qquad
 dY_k=2\widehat d_k\cdot dW_t+
                  (\gamma_k+2\|\widehat d_k\|^2)\,dt,\qquad Y_k(0)=0.
 \tag{RNI10}
\]
All displayed processes are from one original spin sample and its whole observation filtration.

For \(p>0\) and \(T\ge0\) such that
\[
 D_{p,\rho}(T):=1-p(e^{2\rho T}-1)>0,
\]
the new finite inverse-moment estimate is
\[
 \boxed{\quad
 E_{\rm actual}\,a_k(O_T)^{-p}
 \le D_{p,\rho}(T)^{-1/(2\rho)} .
 \quad}
 \tag{RNI11}
\]
It is uniform in graph size, finite nonnegative couplings, source, rates and active root subject to RNI1 and the full-space norm bound.

Here is the full coefficient check. For \(0\le u\le T\), define
\[
 b(u)=\frac{p e^{2\rho(T-u)}}
             {1-p(e^{2\rho(T-u)}-1)},\qquad
 c(u)=-\frac1{2\rho}\log[1-p(e^{2\rho(T-u)}-1)] .
\]
Then \(b(T)=p\), \(c(T)=0\), \(b'=-2\rho b(1+b)\), and \(c'=-b\). For
\(Z_u=\exp\{b(u)Y_k(u)+c(u)\}\), its drift divided by \(Z_u\) is
\[
 c'+b\gamma_k+(2b+2b^2)\|\widehat d_k\|^2+b'Y_k
 \le -b+b+2\rho b(1+b)Y_k-2\rho b(1+b)Y_k=0 .
\]
Stopping on bounded \(Y_k\) levels makes the stochastic integral a true martingale. The stopped expectation is at most \(Z_0=e^{c(0)}\). Finite-time sample paths are continuous, so these stopping times tend to infinity almost surely; Fatou's lemma gives RNI11 at \(T\), without assuming the desired uniform exponential moment in advance.

For completeness, every finite model has the needed regularity before any uniform estimate. Deletion scores are bounded in Euclidean norm by \(2\sqrt{q_\Sigma}\), hence so is \(\widehat d_k\); RNI7 bounds \(\gamma_k\). All finite positive partition sums are analytic. Choosing any component of positive \(Q_k\) weight and using \(\zeta_{\Lambda\setminus C}\ge1\), \(\zeta_\Lambda(z)\le\exp(\sum_i\sqrt{q_i}|z_i|)\), gives a finite-model linear envelope for \(Y_k(z)\). Gaussian mixture tails make its ordinary moments finite. The ratios and their needed derivatives have finite-model exponential-linear envelopes as well, because \(\zeta_\Lambda\ge1\); hence all original matrix and curl expectations below exist on every bounded finite time interval. The localization argument does not use these envelopes as volume-uniform constants.

RNI11 is asserted only for its strict positive-denominator interval. At \(p=0\), both sides are one for all times. At \(T=0\), equality holds. At the denominator-zero endpoint the finite right side is not claimed. For fixed \(p,T\), its continuous numerical limit as \(\rho\downarrow0\) is \(e^{pT}\). This is a limit of the formula; a nonempty observed set has \(A_{ii}=q_i>0\), so an active system itself cannot have \(\rho=0\).

For \(\rho\le1\), comparison of the scalar Riccati solutions with the solution for \(\rho=1\) yields the convenient common bound
\[
 E a_k(O_T)^{-p}\le[1-p(e^{2T}-1)]^{-1/2},
 \qquad T<\tfrac12\log(1+1/p).
 \tag{RNI12}
\]
For example \(p=2\) and \(0\le T\le\frac12\log(5/4)\) give \(E a_k^{-2}\le\sqrt2\). The coefficient comparison follows directly from \(b_\rho'(v)=2\rho b_\rho(v)(1+b_\rho(v))\), \(b_\rho(0)=p\), in forward duration \(v\); its integral is the logarithm of the right side in RNI11.

Taking expectations directly in RNI10, using RNI7–9 and Gronwall, gives the all-finite-time auxiliary bounds
\[
 \begin{split}
 E Y_k(t)&\le H_\rho(t):=\frac{e^{2\rho t}-1}{2\rho},\\
 E\int_0^t\|\widehat d_k(u)\|^2du&\le\tfrac12 H_\rho(t),\\
 e^{-t}\le E a_k(t)&\le1,\qquad
 e^{-2t}\le E a_k(t)^2\le1 .
 \end{split}
 \tag{RNI13}
\]
The score integral follows from \(E Y_k(t)=E\int_0^t(\gamma_k+2\|\widehat d_k\|^2)du\), with \(\gamma_k\ge0\). The lower mean bound follows from \(dE a_k/dt=-E(\gamma_ka_k)\ge-Ea_k\); Jensen gives the lower second moment. Here \(H_\rho(t)\to t\) as \(\rho\downarrow0\). These are actual root-response statements, not individual-component likelihood bounds.

## 5. A paid part of the original mass–curl remainder

Let \(\overline B_k^0=E_{Q_k}B_C\), and set
\[
 U_k^{\rm const}(z)=a_k(z)\overline B_k^0,\qquad
 \mathsf G_k^{\rm const}(z)=a_k(z)\gamma_k(z)\overline B_k^0,\qquad
 \theta_k=\frac{4f_k^2\|\overline B_k^0\|_{\rm HS}^2}{T_0}.
 \tag{RNI14}
\]
Thus \(\sum_k\theta_k=1\). These are explicitly the constant-in-\(C\) part of the frozen mark; they are not substituted for \(U_k,\mathsf G_k\). The full \(T_0\) is unchanged. Define \(\mathcal L_{\rm const}(t)=(4/T_0)\sum_k f_k^2E\|U_k^{\rm const}\|_{\rm HS}^2\). Then
\[
 e^{-2t}\le\mathcal L_{\rm const}(t)
     =\sum_k\theta_k E a_k(t)^2\le1 .
 \tag{RNI15}
\]
The scalar RP8 identity may be multiplied by \(\overline B_k^0\), because it is constant in the component variable. This is precisely why this part is separated.

For a matrix field \(V_k\), write
\((\operatorname{curl}V_k)_{ij\ell}=\partial_\ell(V_k)_{ij}-\partial_j(V_k)_{i\ell}\).
Define only the corresponding part of MC8,
\[
 \mathcal R_{\rm const}(t)
 =\frac4{T_0}\sum_k f_k^2E_{P_t}
       \left[\tfrac12\|\operatorname{curl}U_k^{\rm const}\|_{\rm HS}^2
                   -2\langle U_k^{\rm const},\mathsf G_k^{\rm const}\rangle_{\rm HS}\right].
\]
The squared-curl contraction is exact:
\[
 \frac12\|\operatorname{curl}(a_k\overline B_k^0)\|^2
 =4a_k^2\left[
       \|\overline B_k^0\|_{\rm HS}^2\|\widehat d_k\|^2
                 -\|\overline B_k^0\widehat d_k\|^2\right].
 \tag{RNI16}
\]
To verify it, substitute \(\partial_\ell a_k=-2a_k(\widehat d_k)_\ell\), expand both squares, and sum the two equal diagonal terms and the cross contraction. This uses symmetry of \(\overline B_k^0\), not its positive semidefiniteness.

Retaining the nonpositive mass part until its sign is established by RNI7, then using \(a_k^2\le1\) and RNI9/13, gives
\[
 \boxed{\quad
 \mathcal R_{\rm const}(t)
 \le4\sum_k\theta_k E[a_k^2\|\widehat d_k\|^2]
 \le4\rho\sum_k\theta_k E Y_k(t)
 \le2(e^{2\rho t}-1),\qquad t\ge0 .
 \quad}
 \tag{RNI17}
\]
This is a uniform upper bound on this combined curl-plus-mass part, not a claim that it is always nonpositive.

It can also be expressed relative to the **original** \(\mathcal L\). The already established GL8–9 discounted identity and its Gram-averaged nonnegative integrand imply
\(\mathcal L(t)\ge E_{\Pi_0}e^{-t(M_C+M_D)}\).
The old GM8–9 mass bound, on the source-active block whose norm is at most the full \(\rho\), gives \(E_{\Pi_0}(M_C+M_D)\le2(1+\rho)\). Jensen therefore gives the inherited lower estimate
\[
 \mathcal L(t)\ge e^{-2(1+\rho)t}>0.
 \tag{RNI18}
\]
Neither the GL identity nor the GM mass payment is new here. Combining them with the new RNI17 yields
\[
 \boxed{\quad
 \mathcal R_{\rm const}(t)\le
 b_{\rm const,\rho}(t)\,\mathcal L(t),\qquad
 b_{\rm const,\rho}(t)=2e^{2(1+\rho)t}(e^{2\rho t}-1).
 \quad}
 \tag{RNI19}
\]
For \(\rho\le1\), \(b_{\rm const,\rho}(t)\le2e^{4t}(e^{2t}-1)\). These coefficients are dimension independent and integrable on every bounded time interval. No comparison \(\mathcal L_{\rm const}\le\mathcal L\) has been presumed.

## 6. The exact remaining variable-mark and cross terms

Put
\[
 \mathsf E_k=U_k-U_k^{\rm const}
   =E_{Q_k}[R_C^2(B_C-\overline B_k^0)],\qquad
 \mathsf D_k=\mathsf G_k-\mathsf G_k^{\rm const}
   =E_{Q_k}[R_C^2(B_C-\overline B_k^0)\omega_C].
\]
Let \(W_k^{\rm const}=\operatorname{curl}U_k^{\rm const}\) and
\(W_k^{\rm rem}=\operatorname{curl}\mathsf E_k\). Exact expansion of the original MC8 definition gives
\[
 \begin{split}
 \mathcal R_{\rm curl}(t)&=\mathcal R_{\rm const}(t)+\mathcal R_{\rm rem}(t),\\
 \mathcal R_{\rm rem}(t)
 &=\frac4{T_0}\sum_k f_k^2E_{P_t}\left[
     \tfrac12\|W_k^{\rm rem}\|^2+\langle W_k^{\rm const},W_k^{\rm rem}\rangle\right.\\
 &\hspace{34mm}\left.
     -2\langle U_k^{\rm const},\mathsf D_k\rangle
     -2\langle\mathsf E_k,\mathsf G_k^{\rm const}\rangle
     -2\langle\mathsf E_k,\mathsf D_k\rangle\right].
 \end{split}
 \tag{RNI20}
\]
Every expectation in this display is under the original actual \(P_t\), and all original \(Q_k\) sums and root weights remain explicit. Although \(\mathsf E_k(0)=0\) and both curls vanish at zero, \(\mathsf D_k(0)=\operatorname{Cov}_{Q_k}(B_C,M_C)\) need not vanish. In particular the whole remainder is not asserted to start at order \(t\).

Here is an equivalent form identifying the marked covariance still needed. Use the auxiliary finite normalization from RNI5 and define
\[
 \overline B_k=E_{\pi_{k,z}}B_C,\quad
 K_k=\operatorname{Cov}_{\pi_{k,z}}(B_C,\omega_C),\quad
 K_{k,\ell}=\operatorname{Cov}_{\pi_{k,z}}(B_C,(d_C)_\ell).
\]
The covariance of a matrix and a scalar is taken entry by entry. Direct finite differentiation gives
\[
 \begin{split}
 U_k&=a_k\overline B_k,&
 \mathsf G_k&=a_k(\gamma_k\overline B_k+K_k),&
 \partial_\ell\overline B_k&=-2K_{k,\ell},\\
 \mathsf E_k&=a_k(\overline B_k-\overline B_k^0),&
 \mathsf D_k&=a_k[\gamma_k(\overline B_k-\overline B_k^0)+K_k].
 \end{split}
 \tag{RNI21}
\]
In particular the scalar sign \(\gamma_k\ge0\) does not supply an entrywise sign for \(K_k\).

Set
\[
 \mathcal A_{kij\ell}
   =(\overline B_k)_{ij}(\widehat d_k)_\ell
       -(\overline B_k)_{i\ell}(\widehat d_k)_j
       +(K_{k,\ell})_{ij}-(K_{k,j})_{i\ell}.
\]
Then \(W_{kij\ell}=-2a_k\mathcal A_{kij\ell}\), and the exact original combined remainder is also
\[
 \mathcal R_{\rm curl}(t)
 =\frac8{T_0}\sum_k f_k^2E_{P_t}a_k^2
       \left[\|\mathcal A_k\|^2-\gamma_k\|\overline B_k\|_{\rm HS}^2
                            -\langle\overline B_k,K_k\rangle_{\rm HS}\right].
 \tag{RNI22}
\]
There is no posterior-component FKG hypothesis and no omission of the \(a_k^2\) normalization. RNI11 does not bound \(K_k\), \(K_{k,\ell}\), or their contractions against the variable \(\overline B_k\).

For example, a dimension-independent integrable upper bound
\(\mathcal R_{\rm rem}(t)\le b_{\rm rem}(t)\mathcal L(t)\), with the whole signed RNI20 expression retained, would finish this particular MC8 reduction. MC6–8 would then give
\[
 \mathcal L'(t)\le
 \left[b_{\rm const,\rho}(t)+b_{\rm rem}(t)
              +\frac{4t\rho^2}{1-4t\rho}\right]\mathcal L(t),
 \qquad 0<t\rho<1/4.
 \tag{RNI23}
\]
The displayed implication is conditional: **no such bound on \(\mathcal R_{\rm rem}\) is proved here**. The whole \(\mathcal R_{\rm curl}\le0\) conjecture MC9 is not proved or refuted.

## 7. Why initial PSD cannot simply be propagated

There is a useful initial fact, but it does not remove RNI20. Since \(a_k(z)\le a_k(0)=1\) for all real \(z\), its zero-field Hessian is negative semidefinite. Differentiating RNI5 at zero, where \(d_C=0\), gives
\[
 \nabla^2a_k(0)=-2E_{Q_k}B_C=-2\overline B_k^0,
 \qquad \overline B_k^0\succeq0.
 \tag{RNI24}
\]
This is a direct consequence of the inherited DSS maximum and RP differentiation. It is not a PSD assertion about each \(B_C\).

In contrast, \(U_k(z)\), even after its complete original current sum, can be indefinite in a fully adapted positive-source experiment. Take two spins with \(\tanh J=r=1/2\), \(w_1=w_2=1\), and \(q_1=q_2=q=(1+r)^{-1}=2/3\). Then \(F_i=3/2\), \(q_iF_i=w_i\), \(A=q\left(\begin{smallmatrix}1&r\\r&1\end{smallmatrix}\right)\), and \(\rho=1\). This is the unchanged global proportional-rate prescription for this source.

For root \(1\), the exact complete-current probabilities are
\(Q_1(\{1\})=(1-r^2)/(1+r)=1-r\) and \(Q_1(\{1,2\})=r\). The singleton formula follows directly from RNI2; there are only these two possible component sets. Its marks are
\[
 B_{\{1\}}=q\begin{pmatrix}1&r\\r&0\end{pmatrix},
 \qquad B_{\{1,2\}}=A.
\]
With physical fields \(h_1,h_2\),
\(\zeta_\Lambda=\cosh h_1\cosh h_2+r\sinh h_1\sinh h_2\).
If \(v=(1-r)\cosh^2h_2+r\), exact summation yields
\[
 U_1(z)=\frac{q}{\zeta_\Lambda^2}
             \begin{pmatrix}v&rv\\rv&r\end{pmatrix},
 \qquad
 \det U_1=\frac{q^2}{\zeta_\Lambda^4}rv(1-rv).
 \tag{RNI25}
\]
Choose \(h_1=0\), \(h_2=\operatorname{arcosh}2\). Then
\[
 a_1=5/8,\qquad
 U_1=\begin{pmatrix}5/12&5/24\\5/24&1/12\end{pmatrix},
 \qquad \det U_1=-5/576<0 .
 \tag{RNI26}
\]
At zero field \(\overline B_1^0=\left(\begin{smallmatrix}2/3&1/3\\1/3&1/3\end{smallmatrix}\right)\) is PSD, as required by RNI24. The normalized matrix \(\overline B_1=U_1/a_1\) is indefinite at the chosen field as well. Continuity gives an open field neighborhood with the same property, and the actual \(p_t\) is strictly positive everywhere for every \(t>0\). Thus the failure occurs with positive probability under the original actual output, not solely at an unattainable field.

For explicit Gram bookkeeping, \(f_1^2=f_2^2=3/2\), \(\|\overline B_1^0\|_{\rm HS}^2=\|\overline B_2^0\|_{\rm HS}^2=7/9\), and \(T_0=28/3\). The same-root pair weights have \(g\ge q^2=4/9\); no zero-weight example is being used. This is a tree, so the already proved GL19 gives its whole actual \(\mathcal L(t)\le1\). RNI26 is **not** a counterexample to that statement, MC9, or a uniform bound on \(\mathcal L\). It only blocks treating \(U_k\) or \(\overline B_k\) as PSD at positive time. The summed \(U_k^2\) in the already paid AC/MC swapped contraction remains PSD, exactly as before.

## 8. Source, novelty and remaining-scope ledger

The new candidate claims the RNI7 upper drift bound, RNI8–13 inverse-response/logarithmic-score mechanism, the precisely separated constant-mark mass–curl payment RNI17/19, and the finite exact reduction RNI20–23. RNI24 is an elementary explicit consequence of older DSS/RP inputs; RNI25–26 are only the finite PSD calibration serving this reduction. No global priority assertion is made. The existing RP/GL scalar identity, AC/MC swapped-score contraction, GM initial Gram mass, FCM full-trace bound, and OGM off-diagonal-fee bound retain their prior attribution.

The operative local sources are [RP](peer_alb_upstream/root-pair-posterior-budget.md), [GL](peer_alb_upstream/gram-likelihood-forest-payment.md), [AC v2](peer_alb_upstream/actual-pair-score-contraction-v2.md), [MC](peer_alb_upstream/mass-curl-likelihood-interface.md), and [GM](peer_joint_upstream/initial-gram-component-mass.md). Duplication/scope checks also used [FCM](peer_joint_upstream/finite-cycle-mass-curl-payment.md), [OGM](off-diagonal-gram-mass-payment.md), and [MS](peer_joint_upstream/nonisolated-root-score-payment.md). Their exact identities and actual reading ranges are bound in the companion author freeze. The current-law decompositions are inherited through their specified RP/GL statements; this note is not a new full proof audit or a new independent vote on the ancestors.

For the only external field inequality, I personally reopened the official [Ding–Song–Sun v3 HTML](https://arxiv.org/html/2107.09243v3), reading the finite setup, Theorem 1.1, Corollary 1.3 and the short derivative proof of that corollary in Section 3. I do not claim a fresh full-paper proof audit. Ferromagnetic positive association and zero-field induced-domain comparison are the same finite facts used by the cited local sources. There is no reliance on general all-order cumulant monotonicity.

The source comparison was bounded to the cached source neighborhoods named above. In particular the old MS singleton-exclusion supermartingale and its squared-mean score integral are not counted as the new inverse-\(a_k\) theorem. A requested helper navigation was declined because the helper had a higher-priority existing task; it contributed no source conclusion, formula or proof step. No reviewer has participated in this candidate's formation.

The remaining task is the original signed RNI20/22 average, not the separately normalized scalar response and not a new static cut-prior fee. Positive-time moving deletion matrices in the fourth tensor are a further issue even if that remainder is paid. No infinite-volume law for \(Q_k\) or \(\Pi_0\), exchange of limits, original three-dimensional positive amplitude, or solution of the full conformal-limit problem follows from this finite manuscript. All mathematics here was carried out analytically. Tools were used for source reads, text, metadata and primary-source retrieval; no mathematical program was run. Only new scratch author objects were written, and all existing frozen files, repository paths, peers and remote refs remain unchanged.

