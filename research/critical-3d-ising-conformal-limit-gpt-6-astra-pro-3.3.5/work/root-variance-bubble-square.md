# Root variance, the original bubble-square floor, and a larger vanishing-strength window

Development 45 (RV), unit Ising 3.3.5, 2026-10-09. Author working checkpoint, not frozen or adopted. Authors: root and complex_strip_author; same_component_moment_check41 supplied author-side checks of the root-variance, hit-mark and finite-to-complete arguments. None is an independent reviewer of this manuscript. Proposed canonical destination: work/root-variance-bubble-square.md.

The principal original-model increment is a lower bound on the complete initial fourth-cumulant square with two bubble factors. Combined with the already proved CV response estimate, it gives a larger, explicit vanishing-strength window. The general matrix positivity used in its derivation already appears in PR22; the scalar variance payment already appears in EQ11--12; the logarithmic bubble theorem is the older peer 3.3.3 Hardy result, also already adopted in this unit. These inputs are credited separately from the new combination.

The companion finite-graph statement pays the mark that the full root component is nontrivial, for the actual observation law at every strength, and gives its initial marked matrix a rank-one lower bound. It does not assert domination of every increasing component mark or close the full moving Gram/Hessian kernel in RP5. The separately frozen GL44 forest manuscript is not modified or used to infer a general-loop theorem.

## 1. Finite model and the retained original root law

Let \(\Lambda\) be a finite graph with finite pair couplings \(J_{ij}\ge0\), zero initial field and free boundary. Write
\[
 G_{xi}=E_0[\sigma_x\sigma_i],\qquad
 X=\sum_{x\in\Lambda}w_x\sigma_x,\quad w_x\ge0,\qquad
 F_k=E_0[X\sigma_k],\qquad V=E_0X^2.
 \tag{RV1}
\]
The source is the whole displayed \(X\). For a finite observed set \(I\subseteq\Lambda\), retain the prescribed rates \(q_i\ge0\), put \(s_i=\sqrt{q_i}\sigma_i\), and set
\[
 \mathcal T_{0,I}=\sum_{k,i,j\in I}
       \kappa_4(X,s_k,s_i,s_j)^2,\qquad
 J_I=\mathcal T_{0,I}/(6V)\quad(V>0).
 \tag{RV2}
\]
Every sum uses ordered labelled occurrences, including coincident physical sites. The finite inequalities through RV11 need no adaptation assumption.

For \(U\subseteq\Lambda\), use the normalized partition function
\[
 Z_U(h)=2^{-|U|}\sum_{\sigma_U}
 \exp\!\left(\sum_{\{i,j\}\subset U}J_{ij}\sigma_i\sigma_j+
                       \sum_{i\in U}h_i\sigma_i\right).
 \tag{RV3}
\]
The old source-plus-vacuum representation NL1--3 is retained as follows. For \(C\ni k\), let \(W_{xk}(C)\) be the sum of products of current weights on the induced graph \(C\), with boundaries \(\{x\}\triangle\{k\}\) and \(\varnothing\), and with the entire union connected from \(k\) through every vertex of \(C\). It is zero unless \(x\in C\). When \(x=k\), the root is retained even for \(C=\{k\}\). The edge weight for a current \(n\) is \(\prod_e J_e^{n_e}/n_e!\).

Define
\[
 M_{X,k}(C)=\sum_xw_xW_{xk}(C),\quad
 a_C=\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)},\quad
 Q_{X,k}(C)=\frac{M_{X,k}(C)a_C^2}{F_k},
\]
\[
 R_C(h)=
 \frac{Z_{\Lambda\setminus C}(h)/Z_{\Lambda\setminus C}(0)}
      {Z_\Lambda(h)/Z_\Lambda(0)}.
 \tag{RV4}
\]
For \(F_k>0\), \(Q_{X,k}\) is exactly the old probability law of the full root component, and
\[
 \operatorname{Cov}_h(X,\sigma_k)
       =F_k E_{Q_{X,k}}R_C(h)^2.
 \tag{RV5}
\]
There is no replacement by a path, a fixed-source Jensen bound, or a new posterior component law. The corresponding endpoint law \(Q_{x,k}\), when \(G_{xk}>0\), satisfies
\[
 Q_{X,k}=\sum_{x:G_{xk}>0}\frac{w_xG_{xk}}{F_k}\,Q_{x,k}.
 \tag{RV6}
\]
This positive mixture will also be used for the root mark.

## 2. Preserve the root variance in the mixed-field covariance inequality

Theorem 1.1 of [Ding--Song--Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), states, on this finite ferromagnet, for arbitrary real \(g\), nonnegative \(a\), and every site \(x\),
\[
 m_x(g+a)-m_x(g-a)\le m_x(a)-m_x(-a).
 \tag{RV7}
\]
The theorem's field assumptions matter: \(g\) can have mixed signs, while \(a\) is coordinatewise nonnegative. This author freshly read the official statement, its model definitions, and the indicated part of the proof of Corollary 1.3; no complete fresh reading of the whole primary proof is claimed.

Take \(a=M e_k\), keep a finite real \(g=h\) fixed, and let \(M\to\infty\). Finite full support identifies the limits with conditioning on \(\sigma_k=+1\) and \(-1\). At zero field the corresponding conditional means are \(G_{xk}\) and \(-G_{xk}\). Thus
\[
 0\le E_h[\sigma_x\mid\sigma_k=+1]
       -E_h[\sigma_x\mid\sigma_k=-1]\le2G_{xk}.
\]
The lower inequality is the finite ferromagnetic association statement; it also follows from the positive covariance representation. For \(x=k\), the difference is exactly \(2\).

If \(p=P_h(\sigma_k=+1)\), direct conditioning gives
\[
 \operatorname{Cov}_h(\sigma_x,\sigma_k)
 =2p(1-p)\big(E_h[\sigma_x\mid\sigma_k=+1]
                  -E_h[\sigma_x\mid\sigma_k=-1]\big).
\]
Since \(4p(1-p)=\operatorname{Var}_h\sigma_k\), summation with the original nonnegative \(w_x\) proves
\[
 \boxed{\quad
 0\le\operatorname{Cov}_h(\sigma_x,\sigma_k)
       \le G_{xk}\operatorname{Var}_h\sigma_k,\qquad
 0\le\operatorname{Cov}_h(X,\sigma_k)
       \le F_k\operatorname{Var}_h\sigma_k .
 \quad}
 \tag{RV8}
\]
This retains the factor already visible in DSS's conditional-probability calculation (3.2), rather than replacing it by one. If \(G_{xk}=0\), the endpoint covariance is zero for all finite real \(h\); if \(F_k=0\), so is the source covariance. Derivatives then vanish as well. Such channels need no normalized root law. The case \(x=k\) is included exactly, not obtained by division by a vanishing off-diagonal correlation.

## 3. Rank-one extraction from the old matrix positivity

For \(F_k>0\), let
\[
 \mathsf B_C(i,j)=\sqrt{q_iq_j}
       [G_{ij}-G^{\Lambda\setminus C}_{ij}],\qquad
 U_k=E_{Q_{X,k}}\mathsf B_C,\qquad
 v_k(i)=\sqrt{q_i}G_{ki}\quad(i,j\in I).
 \tag{RV9}
\]
The deleted correlation is extended by zero when an index lies in \(C\). Individual \(\mathsf B_C\) are not assumed positive semidefinite.

Put \(h_i=\sqrt{q_i}z_i\) on \(I\) and zero elsewhere. Finite analyticity and spin-flip symmetry give
\[
 E_QR_C(h)^2=1-z^\top U_kz+O(\|z\|^4),\qquad
 \operatorname{Var}_h\sigma_k
       =1-(z^\top v_k)^2+O(\|z\|^4).
\]
Apply RV8 and RV5, noting equality at \(z=0\). Every signed direction yields
\[
 \boxed{\,U_k\succeq v_kv_k^\top\,},\qquad
 -\kappa_4(X,\sigma_k,s_i,s_j)=2F_kU_k(i,j).
 \tag{RV10}
\]
Zero rates present no difficulty in this proof.

The underlying PSD fact is not new: PR22 already proves that fixing the first two nonnegative source legs makes the negative fourth-cumulant Hessian PSD in the remaining signed directions. When \(k\in I\) and \(q_k>0\), the same RV10 follows directly from that old fact and the repeated-label row
\(U_k(k,k)=q_k\), \(U_k(k,i)=\sqrt{q_kq_i}G_{ki}\), by the Schur complement. RV8 supplies the formulation without a positive root rate. The current law is only an interpretation of the averaged matrix; no pointwise PSD of a deletion matrix is inferred.

Write \(U_k=v_kv_k^\top+P_k\), where \(P_k\succeq0\). Then
\(\|U_k\|_{\rm HS}^2=\|v_k\|^4+2v_k^\top P_kv_k+\|P_k\|_{\rm HS}^2\ge\|v_k\|^4\).
Using RV2 and RV10 gives the exact finite-observation lower bound
\[
 \boxed{\quad
 \mathcal T_{0,I}\ge
 4\sum_{k\in I}q_kF_k^2
        \left(\sum_{i\in I}q_iG_{ki}^2\right)^2 .
 \quad}
 \tag{RV11}
\]
Terms with \(q_k=0\) vanish. Terms with \(F_k=0\) are interpreted as zero using RV8, without division. If all relevant terms vanish, RV11 is an unnormalized statement and no positive ratio is asserted.

## 4. The complete original Gaussian bubble-square floor

Return to the prescribed nearest-neighbor critical free state
\(\mu_{\beta_c}^{\mathrm f}\) on \(\mathbb Z^3\). For a real \(R\ge1\), preserve exactly
\[
 w_i=e^{-|i|_2^2/(2R^2)},\quad W_p=\sum_iw_i^p,\quad W=W_1,\quad
 X=\sum_iw_i\sigma_i,\quad F_i=(G*w)_i,\quad
 \lambda=F_0,\quad q_i=w_i/\lambda,\quad V=EX^2,
\]
\[
 \mathcal B_R=\sum_z w_zG(z)^2,\qquad
 \mathcal T_0=\sum_{k,i,j\in\mathbb Z^3}
        \kappa_4(X,s_k,s_i,s_j)^2,\qquad J=\mathcal T_0/(6V).
 \tag{RV12}
\]
Here \(G(z)=E_{\mu_{\beta_c}^{\mathrm f}}\sigma_0\sigma_z\). The bubble has this exact Gaussian width; it is not the wider Gaussian bubble used in some other capacity notes.

The previously established SR20--21/RC5/FD22--23/SL7--10 give
\[
 1\le\mathcal B_R\le\lambda\le W,\quad
 \lambda w_k\le F_k\le\lambda,\quad V\le\lambda W,\quad
 W_5\ge5^{-3/2}W,\quad W\le C_1R^3,
 \quad C_1=(1+\sqrt{2\pi})^3.
 \tag{RV13}
\]
The first comparison involving the bubble follows also directly from \(G(0)=1\) and \(0\le G\le1\). Weighted Cauchy--Schwarz gives \(\lambda^2\le W\mathcal B_R\).

Apply the same even-covariance Gaussian cosh calculation to \(G^2\):
\[
 \begin{aligned}
 \sum_iw_iG(i-k)^2
 &=w_k\sum_z w_zG(z)^2
                    \cosh(k\cdot z/R^2)\\
 &\ge w_k\mathcal B_R.
 \end{aligned}
 \tag{RV14}
\]
All sums converge absolutely; the two signs of the exponential are paired using \(z\leftrightarrow-z\). The analogous calculation for \(G\) is the already credited \(F_k\ge\lambda w_k\).

Use RV11 with the complete original tensor, after the passage justified below. Substitution of these two cosh lower bounds yields
\[
 \begin{aligned}
 \mathcal T_0
 &\ge4\sum_k\frac{w_k}{\lambda}F_k^2
       \left(\frac1\lambda\sum_iw_iG(i-k)^2\right)^2\\
 &\ge\frac{4W_5}{\lambda}\mathcal B_R^2 .
 \end{aligned}
\]
Consequently
\[
 \boxed{\quad
 J\ge\frac{2W_5\mathcal B_R^2}{3\lambda V}
      \ge\frac{2W_5\mathcal B_R^2}{3\lambda^2W}
      \ge\frac{2}{3\,5^{3/2}}\frac{\mathcal B_R^2}{\lambda^2}.
 \quad}
 \tag{RV15}
\]
SL4/SL15 has one factor \(\mathcal B_R\). At the same original \(R,\lambda,V,W_5\), RV15 improves that displayed lower bound by the actual factor \(\mathcal B_R\ge1\). It is a new use of the full matrix and complete Gaussian sum, not a new repeated-spin identity.

For an arbitrary finite observation set \(I\) in the original state, the valid lower bound is instead
\[
 \mathcal T_{0,I}\ge\frac4\lambda
       \sum_{k\in I}w_k^3
       \left(\sum_{i\in I}w_iG(i-k)^2\right)^2.
 \tag{RV16}
\]
There is no substitution of \(w_k\mathcal B_R\) into an arbitrary restricted inner sum. The full \(X,\lambda,V\) remain those in RV12.

Here is the precise limit order. Fix \(R\), the original rates and a finite \(I\). First exhaust genuine finite free spin boxes while restricting the Gaussian source to the spin box. Its omitted source tail is bounded deterministically by \(\sum_{x\notin\Lambda_L}w_x\to0\). Finite-dimensional spin correlations and every fixed source cumulant therefore converge to the original infinite-state quantities. Define the limiting \(U_{k,I}\) by the cumulant identity in RV10, for \(F_k>0\). The PSD cone in a finite matrix space is closed, so the rank-one inequality passes to this limit. This step does not require an infinite-volume component probability law. Then exhaust \(I\) in the fixed original state. Both sides of RV11 are monotone sums of nonnegative terms and converge to their complete expressions. Finiteness follows from \(|X|\le W\), \(|G|\le1\), and \(\sum_iq_i=W/\lambda<\infty\). Gaussian translation-invariant lower bounds are applied only after the original state is recovered. Positive-time complete observations below use the old CV construction, not a new current-law limit.

## 5. Consequence for the actual response, with the old CV bridge

For the actual record \(Y_i(t)=\sqrt{tq_i}\sigma_i+Z_i\), let \(M_t=E[X\mid Y(t)]\), \(L_t\) be its best linear predictor, and \(N_t=E|M_t-L_t|^2\). All \(Z_i\) are independent standard Gaussians independent of the original spins. Set
\[
 B_{\rm cub}(t)=(1+t)^3+2t^3,\quad
 c(t)=\frac{(1-t)^2}{B_{\rm cub}(t)},\quad
 \alpha_t=\frac{1-t}{B_{\rm cub}(t)},\quad
 \widetilde X_t=L_t-\alpha_t t^{3/2}H_t.
 \tag{RV17}
\]
Here \(H_t\) is exactly the complete covariance-normal-ordered cubic of CV27. For finite \(I\), its formula is
\[
 H_{t,I}=\frac16\sum_{i,j,k\in I}d_{ijk}
 [Y_iY_jY_k-(C_t)_{ij}Y_k-(C_t)_{ik}Y_j-(C_t)_{jk}Y_i],
 \quad d_{ijk}=-\kappa_4(X,s_i,s_j,s_k),
\]
where \(C_t=\mathrm{Id}+t\operatorname{Cov}_0(s)\); CV constructs the exhaustion-independent complete \(L^2\) limit. Its original all-real Gaussian calibration verifies the required adaptation and covariance norm bounds without recalibrating \(q\) on finite boxes.

The already proved CV22--27 state, for \(0<t<1\),
\[
 c(t)J\le\frac{N_t}{t^3V}\le J+2t,\qquad
 \frac{E|M_t-\widetilde X_t|^2}{t^3V}
       \le2t+[1-c(t)]J,\qquad 0\le1-c(t)\le5t.
 \tag{RV18}
\]
No additional posterior expansion is used here. Define
\[
 A_R=\frac{\lambda_R^2}{\mathcal B_R^2}.
 \qquad
 1\le A_R\le\min\{\lambda_R^2,W_R/\mathcal B_R\}.
 \tag{RV19}
\]
Dividing RV18 by the same positive \(J\), and using RV15, proves
\[
 \boxed{\quad
 c(t)\le\frac{N_t}{t^3VJ}
       \le1+3\,5^{3/2}tA_R,\qquad
 \frac{E|M_t-\widetilde X_t|^2}{t^3VJ}
       \le5t+3\,5^{3/2}tA_R.
 \quad}
 \tag{RV20}
\]
The sharper actual coefficient \(3\lambda V/(W_5\mathcal B_R^2)\) may replace \(3\,5^{3/2}A_R\). Thus for any sequence of real scales \(R_m\ge1\) and \(0<t_m<1\),
\[
 t_m A_{R_m}\longrightarrow0
 \quad\Longrightarrow\quad
 \frac{N_{t_m}}{t_m^3V_{R_m}J(R_m)}\longrightarrow1,\qquad
 \frac{E|M_{t_m}-\widetilde X_{t_m}|^2}
      {t_m^3V_{R_m}J(R_m)}\longrightarrow0.
 \tag{RV21}
\]
Indeed \(A_R\ge1\) makes \(t_m\to0\), paying the separate \(5t_m\) term. The sufficient condition \(t_RW_R/\mathcal B_R\to0\) follows from RV19. Relative convergence allows \(J(R_m)\to0\).

## 6. A genuine scale-only improvement using the already proved Hardy bubble

The older peer 3.3.3 manuscript [critical-bubble-hardy-growth.md](https://github.com/TheorySwampland/ising-model/blob/4b5dadc67212cada52bdc585c08c866f338aa2de/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/critical-bubble-hardy-growth.md), H2, proves for this same critical free Ising state
\[
 B_R^\square:=\sum_{|z|_\infty\le R}G(z)^2
             \ge c_H\log(2+R)\qquad(R\ge1).
 \tag{RV22}
\]
Its complete main and review were read and bound at the immutable commit recorded in the source file. The review discloses prior author-side participation and is not counted here as a new nonauthor vote. This unit's OP and DS already credit H2.

For clarity, the exact old input to H2 is [Duminil-Copin--Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), Theorem 1.3 at the fixed \(\beta_c>0\), with \(L(\beta_c)=\infty\), together with both MMS comparisons in the introduction's footnote 1. Set \(a(n)=G(ne_1)\) and \(\chi_L=\sum_{|z|_\infty\le L}G(z)\), always in the same infinite state. Those statements give, for all sufficiently large integer \(n\),
\[
 c_0\le a(n)\left[\chi_{4n}
                +n\sum_{j=0}^{4n}(j+2)a(j)\right],
 \qquad
 a(|z|_1)\le G(z)\le a(|z|_\infty).
\]
The credited Hardy proof sets \(b_j=(j+1)a(j)\) and uses the uniformly bounded rectangular operator \(K_{nj}=n^{-1}\mathbf1_{\{j\le4n\}}\) on \(\ell^2\). The bound follows by weighted row and column sums with weights \((j+1)^{-1/2}\), including column zero. The displayed inequality implies \(c/n\le b_n(Kb)_n\); sum in \(n\), then use Cauchy--Schwarz and the bounded operator to get \(c\log N\le C\sum_{j\le4N}b_j^2\). The \(\ell^1\) shell count \(4j^2+2\ge(j+1)^2\), the lower MMS direction and the onsite term convert this to \(B_{4N}^\square\ge c\log N-C\). Rounding \(N=\lfloor R/4\rfloor\) and retaining \(G(0)^2=1\) covers all real \(R\ge1\). This records the input and mechanism already proved in H1--15; it is not a new claim of a logarithmic bubble theorem.

On the cube in RV22, \(|z|_2^2\le3R^2\), hence \(w_z\ge e^{-3/2}\). Consequently
\[
 \mathcal B_R\ge e^{-3/2}B_R^\square
       \ge c'_H\log(2+R),\qquad
 A_R\le C\,\frac{R^3}{\log(2+R)}.
 \tag{RV23}
\]
RV21 therefore holds whenever \(R\to\infty\) through arbitrary real scales and
\[
 \boxed{\qquad
       t_R\,\frac{R^3}{\log(2+R)}\longrightarrow0.
       \qquad}
 \tag{RV24}
\]
This enlarges SL25's displayed scale-only sufficient window \(t_RR^3\to0\). For instance \(t_R=R^{-3}\sqrt{\log(2+R)}\) eventually lies in \((0,1)\) and satisfies RV24, while it does not satisfy that older scale-only condition. This comparison concerns the explicit sufficient windows, not a necessity threshold or an assertion that every sharper data-dependent old bound fails on that example. No power law for \(\lambda_R\), positive limiting amplitude, or superlogarithmic lower bound has been assumed. The comparison covariance in DC3 is not the original Ising covariance and is not an input.

## 7. General-loop payment for the nonisolated-root mark

This companion result is finite and uses the original \(Q_{X,k}\) of RV4. Put
\(\phi_k(C)=\mathbf1_{\{C\ne\{k\}\}}\). On its support this is equivalently the event that \(C\) hits a positive-coupling neighbor of \(k\). Arbitrary other hit sets or arbitrary increasing marks are not substituted for \(\phi_k\).

First integrate DSS with every path fixed explicitly. On a finite zero-field ferromagnet \(H\), let \(f(g)=\log Z_H(g)\) and let \(\eta\ge0\). For each fixed real vector \(g\), put \(F_g(s)=f(g+s\eta)+f(g-s\eta)-2f(g)\), \(0\le s\le1\). Then
\[
 F_g'(s)=\eta\cdot[m(g+s\eta)-m(g-s\eta)]
       \le2\eta\cdot m(s\eta).
\]
Each coordinate inequality is RV7 with nonnegative perturbation \(s\eta\); its multiplier \(\eta_i\) is nonnegative. Integrate this ordinary finite-dimensional derivative from zero to one, using \(F_g(0)=0\), to obtain
\[
 f(g+\eta)+f(g-\eta)-2f(g)\le2[f(\eta)-f(0)],
 \qquad
 \frac{Z_H(g+\eta)Z_H(g-\eta)}{Z_H(g)^2}
          \le\frac{Z_H(\eta)^2}{Z_H(0)^2}.
 \tag{RV25}
\]
The path \(g\) is held fixed throughout. No monotonicity along a mixed-sign field ray is asserted.

Delete \(k\), let \(H=\Lambda\setminus\{k\}\), set \(\eta_i=J_{ki}\ge0\), and write the full field as \(h=(b,g)\). Define \(P_\pm=Z_H(g\pm\eta)\), \(P_0=Z_H(g)\). The normalized partition convention gives exactly
\[
 Z_\Lambda(b,g)=\tfrac12(e^bP_++e^{-b}P_-),\quad
 Z_\Lambda(0)=Z_H(\eta),\quad
 p_0:=Q_{k,k}(\{k\})=
          \left(\frac{Z_H(0)}{Z_\Lambda(0)}\right)^2.
 \tag{RV26}
\]
The singleton current weight is one. The total \(k,k\) channel is \(\operatorname{Var}_h\sigma_k=P_+P_-/Z_\Lambda(h)^2\), whereas its singleton contribution is \(p_0R_{\{k\}}(h)^2=P_0^2/Z_\Lambda(h)^2\). Therefore
\[
 E_{Q_{k,k}}[R_C(h)^2\phi_k(C)]
 =\operatorname{Var}_h\sigma_k
       \left(1-\frac{P_0^2}{P_+P_-}\right)
 \le(1-p_0)\operatorname{Var}_h\sigma_k.
 \tag{RV27}
\]
Convexity of \(f\) gives \(P_+P_-\ge P_0^2\), so the bracket is nonnegative. RV25 gives \(P_0^2/(P_+P_-)\ge p_0\), the direction used in the upper bound.

If \(x\ne k\) and \(G_{xk}>0\), the full root component under \(Q_{x,k}\) contains both endpoints, so \(\phi_k=1\). RV8 bounds this entire endpoint channel by \(\operatorname{Var}_h\sigma_k\). Mix these channels with the unchanged positive weights in RV6, including the \(x=k\) contribution (whose weight is \(w_k/F_k\)). This proves
\[
 \boxed{\quad
 E_{Q_{X,k}}[R_C(h)^2\phi_k(C)]
       \le p_k\operatorname{Var}_h\sigma_k,\qquad
 p_k=Q_{X,k}(\phi_k=1)=1-\frac{w_k}{F_k}p_0.
 \quad}
 \tag{RV28}
\]
If \(w_k=0\), \(p_k=1\). If \(k\) is isolated and \(F_k>0\), then \(F_k=w_k\), \(p_0=1\), and both sides are zero. Zero-\(G\) channels are omitted as in RV8. No conditioning on a zero-probability hit event is used.

For the actual finite observed record \(Y_I(t)\), its posterior field is \(h_i=tq_i\sigma_i+\sqrt{tq_i}Z_i\) on \(I\). Conditional variance under this one joint law gives
\[
 E\operatorname{Var}(\sigma_k\mid Y_I(t))
       \le b(tq_k),\qquad
 b(u)=E\operatorname{sech}^2(uS+\sqrt uZ)
       =e^{-u/2}E\operatorname{sech}(\sqrt uZ)
       \le e^{-u/2},
 \tag{RV29}
\]
when \(k\in I\). This is the old EQ11--12 payment: conditioning on the single available coordinate \(Y_k\) supplies an upper bound, while the target remains the whole \(Y_I\). The spin \(S\) is fair and independent of \(Z\); its actual field density for \(u>0\) is \(e^{-u/2}\cosh(h)\varphi_u(h)\), which proves the equality. At \(u=0\), use \(b(0)=1\) directly. If \(k\notin I\), use that same upper value one without adding an output. Averaging RV28 yields, for every \(t\ge0\),
\[
 \boxed{\quad
 E_{\rm actual}E_{Q_{X,k}}[R_C(h(t))^2\phi_k(C)]
       \le p_k b(tq_k)\le p_ke^{-tq_k/2}
 \quad(k\in I).
 \quad}
 \tag{RV30}
\]
This positive-time bound retains the actual component-event rarity \(p_k\), the full source mixture, and the shared Gaussian record. The analogous unmarked bound follows already from RV8 with factor one.

There is also a direct initial marked-matrix consequence on an arbitrary finite observed \(I\). Define \(A_{{\rm hit},k}=E_{Q_{X,k}}[\phi_k(C)\mathsf B_C]\), retaining the same weighted matrix as in RV9. In RV28 set \(h_i=\sqrt{q_i}z_i\) on \(I\), with zero field outside \(I\). Its two sides both equal \(p_k\) at \(z=0\), and their expansions are
\[
 p_k-z^\top A_{{\rm hit},k}z+O(\|z\|^4)
 \quad\hbox{and}\quad
 p_k-p_k(z^\top v_k)^2+O(\|z\|^4).
\]
The same signed-direction second-derivative argument as in RV10 proves
\[
 \boxed{\qquad
 E_{Q_{X,k}}[\phi_k(C)\mathsf B_C]
          \succeq p_k v_kv_k^\top .
 \qquad}
 \tag{RV31}
\]
This is an initial matrix bound for the specified nonisolated-root mark on general graphs, including graphs with cycles. It applies even when \(q_k=0\) or \(k\notin I\); no division by a root rate or by \(p_k\) occurs. If \(p_k=0\), the nonnegative indicator is zero \(Q_{X,k}\)-almost surely and the marked matrix is exactly zero. Individual deletion matrices are still not asserted PSD.

## 8. What the new window leaves to prove

RV20 improves the already established additive relative coefficient \(2t/J\). Its remaining scale dependence is the actual \(A_R=\lambda_R^2/\mathcal B_R^2\); no bound on \(\sup_R A_R\) is proved. The fixed-strength target remains precisely CV28: for each \(0<\tau<1\), a finite \(C_\tau\), independent of \(R\), with \(N_t\le C_\tau t^3V_RJ(R)\) for every real \(R\ge1\) and \(0<t\le\tau\). RV24 is a vanishing-strength theorem and does not establish that target.

The existing compactness bridge has a different missing input. The power-tightness manuscript requires a fixed \(\alpha=2\Delta\in(1,2)\) and a full-scale two-point upper bound \(G(x)\le C(1+|x|_\infty)^{-\alpha}\) to get the requested fixed-power tightness. The scalar-limit bridge (F) then still requires a nonzero fixed-power law limit along all real meshes, not only tightness. Neither RV15's possibly vanishing microscopic-collision floor nor RV21's normalized response limit supplies those inputs, a strictly positive macroscopic fourth-defect amplitude, or full higher conformal covariance. The original problem remains open.

RV28--31 pay one specified root-neighbor mark and its initial marked matrix. They do not bound an arbitrary marked mean \(E_Q[\phi(C)\mathsf B_C]\), a joint moving \(C,D\) Hessian kernel, or the entire RP5 average. In particular, the full source-conditioned Gram is a square of a mean, not an interchangeable mean of squares. No posterior mixed-field higher-cumulant sign, pointwise PSD deletion matrix, or zero-radius Taylor expansion is used.

## 9. Attribution, exact reading and author status

The accompanying source JSON records byte identities, immutable remote bindings and exact actual reading ranges. Main direct inputs are DSS Theorem 1.1 and the retained variance factor of its (3.2), NL1--3, old PR22 matrix positivity, SL's original Gaussian facts and single-bubble comparison, CV22--28, EQ11--12, and the old peer Hardy H2. SR20--21 and FD remain credited through the already adopted SL/CV chain; this manuscript does not claim a fresh complete review of those ancestors.

Targeted ancestor searches found the old full-matrix PSD in PR, the repeated-root row in NL, and the single-bubble floor in SL. They also found other bubble or squared-bubble appearances in conditional capacity statements and comparison-covariance papers, with different hypotheses or quantities. No previously read text in this bounded search contained RV15's complete \(W_5\mathcal B_R^2/\lambda\) floor. This is an overlap statement about the actual reading, not a repository-wide or literature-wide novelty certification.

The recent peer 3.3.3 regression/MTP2 intake is preserved separately in the batch44 peer reading note. Its five-spin MTP2 example contains a quartic interaction and is not a ferromagnetic-pair Ising counterexample. Its small pairwise-Ising inverse-M theorem concerns a different regression matrix. Neither result is a premise for RV1--31. The single-pin hit identity considered before this manuscript was recognized as an uncontracted version of old GM7 and is not registered as new.

All mathematics was done analytically. Programs were used only for reading, retrieval and byte/line/hash metadata. No mathematical program, enumeration, symbolic checker, simulation or old test was run. Only new scratch author files were written. The GL44 three frozen files, other old freezes, canonical repository files, other units and remote refs were left unchanged. This checkpoint and its source need a new complete nonauthor review before adoption.
