# Off-diagonal covariance payment for the original actual Gram mass

Ising 3.3.9, 2026-10-12 UTC. Mathematical author: /root/repeated_sector_bounds. Candidate identity: OGM-author-v1. This is a new author manuscript, with no independent review at its author freeze. Root assigned the original joint-likelihood problem and requested source checking and an explicit original-lattice boundary; root supplied no derivation of the coordinate absorption, estimates, or applications below. These task instructions and the author's checks are not independent review.

The finite result is an upper bound for the unchanged original current-component Gram average in terms of the off-diagonal covariance square
\[
 \mathcal S=\sum_{i\ne j}q_iq_jG_{ij}^{\,2}.
\]
The diagonal observation cost is absorbed using the exact identity \(s_i^2=q_i\) at coordinates outside a deleted set. This gives a uniform positive-time bound on any class where \(\mathcal S\) is uniformly bounded, without bounding the number of observed sites or \(\sum_iq_i\). A related sufficient criterion pays the original MC mass–curl remainder. In particular, uniform positive sources on complete graphs with any finite uniform nonnegative coupling have a size-independent original Gram-mass bound; a specified high-temperature subfamily also has a size-independent MC9 interval.

The general finite-graph bound by an absolute constant without a hypothesis controlling \(\mathcal S\) remains OPEN. No scale-uniform bound for this fee in the original three-dimensional critical Gaussian-source normalization is established here. The actual moving fourth-cumulant tensor is different from the fixed initial-matrix Gram mass paid here, and its remaining comparison is not supplied. The original all-real-Schwartz non-Gaussian conformal scaling-limit conjunction remains OPEN.

## 1. Original finite model, component law, and Gram measure

Let \(\Lambda\) be a finite loopless graph, with finite pair couplings \(J_e\ge0\), zero external field, and free Ising law \(\mu_\Lambda\). Multiple edges, if initially present, can be combined by summing their finite pair couplings. Write
\[
 X=\sum_{x\in\Lambda}w_x\sigma_x,\qquad
 w_x\ge0,\qquad G_{ij}=E_0\sigma_i\sigma_j,\qquad F=Gw.
\]
The full source, including unobserved sites, remains \(X\). Fix nonnegative rates with \(q_iF_i\le w_i\). Let \(I=\{i:q_i>0\}\), \(s_i=\sqrt{q_i}\sigma_i\), and
\[
 Q=\operatorname{diag}(q_i)_{i\in I},\qquad
 A=\operatorname{Cov}_0(s)=\sqrt Q\,G\sqrt Q,\qquad
 \rho=\|A\|_{\mathrm{op}}\le1,\qquad
 \mathcal S=\sum_{\substack{i,j\in I\\i\ne j}}A_{ij}^{\,2}.
 \tag{OGM1}
\]
The operator hypothesis is on the full observation space \(I\), not just source-active coordinates. It is stated separately from adaptation: source-free observed components do not get this cap from \(qF\le w\) alone. The rates are not probability weights, and no uniform bound on their sum is assumed. We have \(A\succeq0\), \(A_{ij}\ge0\), \(A_{ii}=q_i\), and \(q_i\le\rho\).

We recall the original finite current law explicitly. Normalize
\[
 Z_U(0)=2^{-|U|}\sum_{\sigma_U}
          \exp\left(\sum_{e\subset U}J_e\sigma_e\right).
\]
For marked endpoints \(x,k\in C\), let \(W_{xk}(C)\) sum the two original current weights on the induced graph \(C\), with boundaries \(\{x\}\triangle\{k\}\) and \(\varnothing\), and with their complete positive-support union connected on all vertices of \(C\). Each current weight is \(\prod_eJ_e^{n_e}/n_e!\). Singleton components are allowed. When \(x=k\), the parity sources cancel but the physical marked root remains. For \(F_k>0\), the original sourced-plus-vacuum complete-component probability is
\[
 Q_k(C)=\frac{\sum_xw_xW_{xk}(C)}{F_k}
          \left[\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)}\right]^2.
 \tag{OGM2}
\]
Its normalization and the field covariance decomposition are the prior RP identities, retained here. This is neither a single-current law nor a new posterior component law.

Use the weighted field coordinates \(h_i=\sqrt{q_i}z_i\), with zero physical field outside \(I\), and define
\[
 \zeta_U(z)=E_{\mu_U}
       \exp\left(\sum_{i\in U\cap I}z_i\sqrt{q_i}\sigma_i\right),
 \qquad R_C(z)=\frac{\zeta_{\Lambda\setminus C}(z)}{\zeta_\Lambda(z)}.
\]
All deleted means and covariance matrices below are extended by zero on \(C\). Put
\[
 \begin{split}
 m&=E_hs,&m_C&=\widetilde E_{\Lambda\setminus C,h}s,
 &d_C&=m-m_C,\\
 \mathsf C&=\operatorname{Cov}_h(s),&
 \mathsf C_C&=\widetilde{\operatorname{Cov}}_{\Lambda\setminus C,h}(s),&
 B_C&=A-\mathsf C_C(0),\qquad M_C=\sum_{i\in C\cap I}q_i .
 \end{split}
\]
The initial \(B_C\) is symmetric and entrywise nonnegative, with diagonal \(q_i\mathbf1_{\{i\in C\}}\). It need not be positive semidefinite.

An active root is \(k\in I\) with \(f_k=E_0Xs_k=\sqrt{q_k}F_k>0\). For these roots keep the complete ordered-label tensor and original Gram probability:
\[
 \begin{split}
 a_{kij}&=-\kappa_{4,0}(X,s_k,s_i,s_j)=2f_kE_{Q_k}(B_C)_{ij},\\
 T_0&=\sum_{kij}a_{kij}^{\,2},\qquad
 g_k(C,D)=\langle B_C,B_D\rangle_{\mathrm{HS}},\\
 \Pi_0(k,C,D)&=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
 \end{split}
 \tag{OGM3}
\]
Every repeated physical label is included. On a supported pair both sets contain \(k\), so \(g_k(C,D)\ge q_k^2>0\) and \(a_{kkk}=2f_kq_k>0\). Expanding the square of the component mean shows that \(\Pi_0\) has total mass one and \(T_0>0\) when an active root exists. An inactive root with \(F_k=0\) has a raw nonnegative current sum identically zero, so its corresponding source response is zero without division by \(F_k\). If there are no active roots, the observed source tensor is zero and no normalized Gram law is formed. In the nontrivial case \(0<\rho\le1\); \(\rho=0\) forces \(I\) empty because \(A_{ii}=q_i\).

## 2. One common actual observation and its exact pair density

Sample one original spin configuration and independent Brownian coordinates, and observe
\[
 z=O_t=t s+B_t^{\rm raw},\qquad
 p_t(z)=\varphi_t(z)e^{-tq_\Sigma/2}\zeta_\Lambda(z),\qquad
 q_\Sigma=\sum_{i\in I}q_i,
 \tag{OGM4}
\]
where \(\varphi_t\) is the centered Gaussian density with covariance \(tI\). Thus \(E[s\mid O_t=z]=m(z)\). In physical coordinates \(h_i=tq_i\sigma_i+\sqrt{tq_i}Z_i\). Their magnitudes have the same independent folded \(N(tq_i,tq_i)\) law used in ALB; the signs retain the original joint actual distribution. The calculations below integrate this entire single output. There are no independent observations or separately resampled amplitudes for \(C,D\).

For fixed deleted sets \(C,D\), not necessarily current-supported for the analytic estimates, define
\[
 N_{C,D}(t)=E_{P_t}[R_C^2R_D^2]>0,\qquad
 \nu_{C,D,t}(dz)=\frac{p_t(z)R_C(z)^2R_D(z)^2}{N_{C,D}(t)}\,dz .
\]
The auxiliary probability \(\nu\) is only notation for this exact normalized pair density. Its unnormalized form is
\[
 \begin{split}
 p_tR_C^2R_D^2
 &=\varphi_t e^{-tq_\Sigma/2}
       \frac{\zeta_{\Lambda\setminus C}^{\,2}
             \zeta_{\Lambda\setminus D}^{\,2}}
            {\zeta_\Lambda^{\,3}}\\
 &=e^{-t(M_C+M_D)}
       \frac{(p^0_{C,t})^2(p^0_{D,t})^2}{p_t^3},\\
 p^0_{C,t}&=\varphi_t
       e^{-t(q_\Sigma-M_C)/2}\zeta_{\Lambda\setminus C}.
 \end{split}
 \tag{OGM5}
\]
Here \(p^0_{C,t}\) is the full-space deleted-signal output density: deleted coordinates still carry noise. The inverse third power, both exterior partitions, and the mass \(M_C+M_D\) with overlap counted twice are retained. Every use of \(\nu\) below restores its original mass \(N_{C,D}\).

For a fixed finite model these masses are finite, strictly positive, and differentiable for \(t>0\), with right-continuous derivatives at zero. Indeed the finite spin sums and their derivatives have exponential-linear envelopes in \(z\), \(\zeta_\Lambda\ge1\) by zero-field spin-flip symmetry and Jensen, and Gaussian tails integrate the resulting envelopes on bounded time intervals. Alternatively the quotient generator in Section 4 gives the derivative directly. None of these finite regularity statements is a volume-uniform Taylor estimate.

The quantity to be paid is precisely
\[
 \mathcal L(t)=E_{\Pi_0}N_{C,D}(t)
   =\frac4{T_0}\sum_kf_k^2E_{P_t}\|U_k(z)\|_{\mathrm{HS}}^2,
 \qquad U_k(z)=E_{Q_k}[R_C(z)^2B_C].
\]
The component average remains inside its square, at the one common output. In particular \(\mathcal L(0)=1\).

## 3. Coordinate absorption under the exact pair probability

We first recall the finite all-real-field input already used and reviewed in AC v2. Ding–Song–Sun Corollary 1.3 bounds truncated pair covariances at arbitrary real fields by the same model's zero-field pair correlations. Finite ferromagnetic positive association supplies their nonnegativity. Applying those facts separately on each induced complement, then zero-field domain comparison, gives
\[
 0\le\mathsf C_{ij},(\mathsf C_C)_{ij},
          (\mathsf C_D)_{ij}\le A_{ij},\qquad
 |\partial_j(d_C)_i|\le A_{ij}.
 \tag{OGM6}
\]
Each covariance matrix is PSD and has operator norm at most \(\rho\). The latter follows for any real vector \(v\) from
\(v^T\mathsf C v\le |v|^TA|v|\le\rho\|v\|^2\), and likewise on complements. This is not a Loewner order between \(\mathsf C\) and \(A\), nor a PSD claim for \(B_C\).

Differentiating the exact logarithm in OGM5 gives
\[
 \nabla^2(-\log\nu_{C,D,t})
      =t^{-1}I+3\mathsf C-2\mathsf C_C-2\mathsf C_D
      \succeq(t^{-1}-4\rho)I.
\]
Consequently the AC scalar Poincare estimate applies:
\[
 \operatorname{Var}_{\nu_{C,D,t}}f
       \le\kappa_t E_{\nu_{C,D,t}}\|\nabla f\|^2,
 \qquad \kappa_t=\frac{t}{1-4t\rho},\qquad 4t\rho<1.
 \tag{OGM7}
\]
For clarity, its normalization is the one for the reversible generator
\(\Delta-\nabla V\cdot\nabla\), with \(V=-\log\nu\): the curvature gives
\(|\nabla P_uf|^2\le e^{-2(t^{-1}-4\rho)u}P_u|\nabla f|^2\), and integration of
\(\operatorname{Var}_\nu f=2\int_0^\infty E_\nu|\nabla P_uf|^2du\) yields OGM7. The detailed finite semigroup and cutoff argument is the reviewed AC12–AC14 input. We only apply it to bounded smooth deletion scores with bounded derivatives. The pair density is even under simultaneous \(z\mapsto-z\); \(m,m_C,d_C\) are odd. Hence \(E_\nu(d_C)_i=0\), without coordinatewise sign symmetry.

The new use of OGM7 separates the own-coordinate derivative from all other derivatives. The deterministic Ising square gives the exact identities
\[
 \partial_i(d_C)_i=
 \begin{cases}
 q_i-m_i^2,& i\in C,\\
 (m_C)_i^2-m_i^2=-(m_i+(m_C)_i)(d_C)_i,&i\notin C .
 \end{cases}
 \tag{OGM8}
\]
For \(i\in C\) its absolute value is at most \(q_i\). For \(i\notin C\), both means have absolute value at most \(\sqrt{q_i}\), so its square is at most \(4q_i(d_C)_i^2\). No sign of \(d_C\), or domination of one deleted mean by the other, is assumed.

Write \(e_i=E_\nu(d_C)_i^2\) and \(r_i=\sum_{j\ne i}A_{ij}^2\). OGM6–OGM8 give
\[
 e_i\le
 \begin{cases}
 \kappa_t(q_i^2+r_i),&i\in C,\\
 \kappa_t(4q_i e_i+r_i),&i\notin C.
 \end{cases}
\]
For \(8t\rho<1\), \(1-4\kappa_tq_i>0\), and the second line can be absorbed:
\[
 \frac{\kappa_t}{1-4\kappa_tq_i}
    =\frac{t}{1-4t\rho-4tq_i}
    \le\frac{t}{1-8t\rho}.
\]
Summing the two classes, keeping the better coefficient on the deleted diagonal, using \(q_i^2\le\rho q_i\), and using \(\kappa_t\le t/(1-8t\rho)\) on the other terms, proves
\[
 \boxed{\quad
 E_{\nu_{C,D,t}}\|d_C\|^2
      \le a_tM_C+b_t\mathcal S,\qquad
 a_t=\frac{t\rho}{1-4t\rho},\qquad
 b_t=\frac{t}{1-8t\rho},\qquad 8t\rho<1 .
 \quad}
 \tag{OGM9}
\]
The same assertion holds for \(d_D\), and for any other fixed deleted set's score under this same even pair law. Empty sets give zero scores; their displayed bound remains valid. Zero rates are absent only from the observation indices, and create no divisions.

OGM9 is not the old full trace cap \(t\operatorname{tr}[A^2(I-4tA)^{-1}]\). The potentially extensive \(\sum_iq_i^2\) outside the deleted set has disappeared into the left side. The remaining diagonal cost is \(a_tM_C\), to be compared with the original negative mass drift, while the off-diagonal cost is explicit.

## 4. Exact pair drift and the original joint bound

For a time-independent smooth function of the actual coordinate \(z\), the expectation generator is
\(\mathscr L=\tfrac12\Delta+m\cdot\nabla\). This follows by applying Ito's formula to \(O_t=t s+B_t^{\rm raw}\) and conditioning the drift on \(O_t\). This is not the fixed-\(t\) reversible generator used in OGM7.

Since \(\Delta\zeta_\Lambda=q_\Sigma\zeta_\Lambda\) and
\(\Delta\zeta_{\Lambda\setminus C}=(q_\Sigma-M_C)\zeta_{\Lambda\setminus C}\), differentiating the quotient gives
\(\mathscr LR_C=-M_CR_C/2\). With \(\nabla R_C=-R_Cd_C\), the product rule therefore gives the existing GL/MC identities
\[
 \mathscr L R_C^2=R_C^2(\|d_C\|^2-M_C),\qquad
 \frac{d}{dt}\log N_{C,D}
   =E_\nu\big[\|d_C\|^2+\|d_D\|^2+4d_C\cdot d_D\big]
          -(M_C+M_D).
 \tag{OGM10}
\]
The cross term has coefficient four, because each squared ratio has derivative \(-2R_C^2d_C\) and the actual generator has Laplacian coefficient one half. Both means and all scores refer to the same output.

The elementary inequality \(4d_C\cdot d_D\le2(\|d_C\|^2+\|d_D\|^2)\), followed by OGM9, yields
\[
 \boxed{\quad
 \frac{d}{dt}\log N_{C,D}(t)
 \le-\frac{1-7t\rho}{1-4t\rho}(M_C+M_D)
          +\frac{6t}{1-8t\rho}\mathcal S,
 \qquad 0<t\rho<1/8.
 \quad}
 \tag{OGM11}
\]
In this interval the retained coefficient of the mass is strictly positive. We never drop an adverse normalization and then label the resulting extensive expression uniform.

Define, for \(0<\rho\le1\),
\[
 \begin{split}
 \Phi_\rho(t)
  &=\int_0^t\frac{6s}{1-8s\rho}\,ds
    =\frac{3}{32\rho^2}
          [-8\rho t-\log(1-8\rho t)],\\
 \Psi_\rho(t)
  &=\int_0^t\frac{1-7s\rho}{1-4s\rho}\,ds
    =\frac{7t}{4}
       +\frac{3}{16\rho}\log(1-4\rho t).
 \end{split}
\]
Both are nonnegative in the stated interval, and \(\Psi_\rho(t)>0\) for \(t>0\). With \(N_{C,D}(0)=1\), integration of OGM11 proves the pair statement
\[
 N_{C,D}(t)\le
       \exp\{\Phi_\rho(t)\mathcal S
                 -\Psi_\rho(t)(M_C+M_D)\}.
 \tag{OGM12}
\]
This bound applies to the exact pair mass itself, under the additional explicit cost \(\mathcal S\), and is consistent with the KH/APM per-pair obstructions whose off-diagonal fee is not uniformly controlled.

Now restore the fixed original Gram probability, without changing a component weight, root weight, or normalizer:
\[
 \boxed{\quad
 \mathcal L(t)
 \le e^{\Phi_\rho(t)\mathcal S}
        E_{\Pi_0}\exp[-\Psi_\rho(t)(M_C+M_D)]
 \le e^{\Phi_\rho(t)\mathcal S},\qquad 0\le t\rho<1/8 .
 \quad}
 \tag{OGM13}
\]
The retained original Laplace factor can improve this bound. It has not been replaced by a new component law.

For every finite class satisfying \(\rho\le1\) and \(\mathcal S\le K<\infty\), the concrete constants
\[
 t_0=\frac1{16},\qquad
 C_0=\exp\left\{\frac{3K}{32}
                      \left(\log2-\frac12\right)\right\}
 \tag{OGM14}
\]
satisfy \(\mathcal L(t)\le C_0\) for all \(0\le t\le t_0\). Indeed the integrand defining \(\Phi_\rho(t)\) increases with both \(t\) and \(\rho\), so \(\Phi_\rho(t)\le\Phi_1(1/16)\). No dimension, rate-sum, or individual-component-probability factor is hidden in \(C_0\).

## 5. Consequence for the original mass–curl remainder

This section uses the already proved MC/FCM definitions and tensor projection, which are recalled to fix every coefficient. Put
\[
 \begin{split}
 \mathcal M(t)&=E_{\Pi_0}[N_{C,D}(M_C+M_D)],\\
 \mathcal E_{\rm self}(t)
   &=E_{\Pi_0}[N_{C,D}E_\nu(\|d_C\|^2+\|d_D\|^2)],\\
 \mathcal E_\nabla(t)
   &=\frac4{T_0}\sum_kf_k^2E_{P_t}\|\nabla U_k\|_{\mathrm{HS}}^2,\\
 W_{kij\ell}
   &=\partial_\ell(U_k)_{ij}-\partial_j(U_k)_{i\ell},\\
 \mathcal E_{\rm curl}(t)
   &=\frac4{T_0}\sum_kf_k^2E_{P_t}\frac12\|W_k\|_{\mathrm{HS}}^2 .
 \end{split}
 \tag{OGM15}
\]
All four quantities are nonnegative. If
\(\mathsf G_k=E_{Q_k}[R_C^2B_C(M_C-\|d_C\|^2)]\), the original MC remainder is
\[
 \mathcal R_{\rm curl}
   =\frac4{T_0}\sum_kf_k^2E_{P_t}
            \left[-2\langle U_k,\mathsf G_k\rangle
                              +\frac12\|W_k\|^2\right].
\]
Expanding the two component means and symmetrizing \(C,D\) under the original Gram law gives the exact old FCM3 balances
\[
 \mathcal L'=-\mathcal M+\mathcal E_{\rm self}+\mathcal E_\nabla,
 \qquad
 \mathcal R_{\rm curl}
       =-\mathcal M+\mathcal E_{\rm self}+\mathcal E_{\rm curl}.
 \tag{OGM16}
\]
In particular the score term in the drift has a positive contribution here; it is retained.

For completeness, if \(F_{ij\ell}=F_{ji\ell}\), the old FCM2 orthogonal symmetrization is
\[
 (\mathsf SF)_{ij\ell}
      =\frac{F_{ij\ell}+F_{i\ell j}+F_{j\ell i}}3,\qquad
 \frac12\sum_{ij\ell}(F_{ij\ell}-F_{i\ell j})^2
      =\frac32\|F-\mathsf SF\|^2\le\frac32\|F\|^2.
\]
To check the coefficient, let \(N=\|F\|^2\) and
\(c=\sum F_{ij\ell}F_{i\ell j}\). The three cross terms in the square of \(\mathsf SF\) are equal by the first-two-index symmetry and relabeling; hence
\(\|\mathsf SF\|^2=(N+2c)/3\), whereas the half-curl norm is \(N-c\). Averaging permutations is the orthogonal projection onto fully symmetric tensors, proving the equality as well as the bound. This applies to \(F=\nabla U_k\); no symmetry involving root \(k\) is assumed.

The derivative
\(\partial_\ell(U_k)_{ij}=-2E_{Q_k}[R_C^2(B_C)_{ij}(d_C)_\ell]\) gives
\(\mathcal E_\nabla=4E_{\Pi_0}[N E_\nu(d_C\cdot d_D)]\le2\mathcal E_{\rm self}\). Individual pair cross scores need not be positive. Combining this with the projection and OGM9 gives
\[
 \begin{split}
 \mathcal E_{\rm self}
      &\le a_t\mathcal M+2b_t\mathcal S\mathcal L,\\
 \mathcal E_\nabla&\le2\mathcal E_{\rm self},\qquad
 \mathcal E_{\rm curl}\le3\mathcal E_{\rm self},\\
 \mathcal L'
      &\le-(1-3a_t)\mathcal M+6b_t\mathcal S\mathcal L,\\
 \mathcal R_{\rm curl}
      &\le-(1-4a_t)\mathcal M+8b_t\mathcal S\mathcal L .
 \end{split}
 \tag{OGM17}
\]
The gradient and curl are not identified with each other or with a moving posterior Hessian. Each pair mass is restored in every line.

Let \(q_*=\min\{q_k:k\text{ is active}\}>0\) for this fixed finite nontrivial model. There is no assumed class-uniform lower bound on \(q_*\). Original root containment gives \(\mathcal M\ge2q_*\mathcal L\). Since \(1-4a_t=(1-8t\rho)/(1-4t\rho)>0\), the following is a sufficient deterministic condition:
\[
 \boxed{\quad
 8t\rho<1,\qquad
 4t\mathcal S(1-4t\rho)
        \le q_*(1-8t\rho)^2
 \ \Longrightarrow\ 
 \mathcal R_{\rm curl}(t)\le0 .
 \quad}
 \tag{OGM18}
\]
Indeed it is exactly \(8b_t\mathcal S\le2q_*(1-4a_t)\). Under this condition,
\(4a_t\mathcal M+8b_t\mathcal S\mathcal L\le\mathcal M\), so OGM17 also yields
\(\mathcal L'\le-\mathcal M/4\le-q_*\mathcal L/2\).

For a fixed terminal time satisfying OGM18, the condition holds at all earlier times: \(4t\mathcal S(1-4t\rho)\) is increasing on \(0\le t\rho<1/8\), and its right side decreases. Thus on the corresponding whole interval the original MC9 sign is paid, and
\(\mathcal L(t)\le e^{-q_*t/2}\le1\). The zero endpoint follows directly from zero scores and \(\mathcal L(0)=1\). This is an additional sufficient criterion with an actual original-rate cost, not a general assertion that \(q_*\) stays positive in an exhaustion.

## 6. Growing complete graphs with their original proportional rates

The complete-graph source and rate identities used here are elementary and already appear in peer MF2; its MF10 gives the high-temperature path method recalled below. Neither this graph benchmark nor these identities are claimed as new. The new conclusion in this section is their application to the original Gram likelihood through OGM13 and OGM18.

Let \(n\ge2\), let every edge of \(K_n\) carry the same finite coupling \(J\ge0\), and set \(w_i=1\). Spin permutation symmetry gives one susceptibility \(F_n=\sum_jG_{ij}\), one off-diagonal correlation \(g_n\ge0\), and \(F_n=1+(n-1)g_n\). Use exactly the original prescription
\[
 \lambda=\max_iF_i=F_n,\qquad q_i=q=1/F_n .
\]
Then \(qF_i=1=w_i\). The matrix \(A=qG\) has nonnegative entries, is PSD, and has all row sums one, so \(\rho=1\). Every source weight, rate, active-root channel, and original Gram denominator is positive. Since \(1\le F_n\le n\),
\[
 qg_n=\frac{1-q}{n-1},\qquad
 \mathcal S=n(n-1)q^2g_n^2
     =\frac n{n-1}(1-q)^2\le2 .
 \tag{OGM19}
\]
Consequently, uniformly in \(n\), every finite uniform \(J\ge0\), and \(0\le t\le1/16\),
\[
 \boxed{\quad
 \mathcal L_{n,J}(t)
       \le\exp\left\{\frac3{16}
                         \left(\log2-\frac12\right)\right\}.
 \quad}
 \tag{OGM20}
\]
There is no small-coupling assumption in OGM20. For \(J>0,n\ge5\), the graph is a single growing positive-coupling block outside the old edge/triangle/chordless-four-cycle articulation class and outside FCM's uniformly bounded connected-block-size hypothesis. This finite application does not give a uniform MC9 interval for all these couplings: \(q_*\) can tend to zero.

For a fully explicit subfamily with unbounded total rate and a paid curl interval, fix \(0<\beta\le1/2\) and choose \(J=\beta/(n-1)\). Here \(\beta\) is a total-coupling parameter of this finite complete-graph family, unrelated to the critical nearest-neighbor coupling on \(\mathbb Z^3\).

We give the needed susceptibility bound directly, so no asymptotic mean-field limit or numerical input is used. The high-temperature expansion with \(\theta_e=\tanh J_e\) gives
\[
 G_{ij}\le
      \sum_{\pi:i\to j\ {\rm self\!-\!avoiding}}
                  \prod_{e\in\pi}\theta_e\qquad(i\ne j).
 \tag{OGM21}
\]
To verify it, every positive-weight edge subset with boundary \(\{i,j\}\) contains a simple path between those vertices. Choose one canonical such path and remove its edges; the remainder is even and avoids those edges. The map to the path and remainder is injective. Factoring its weight and bounding the even sum on the reduced edge set by the full even partition sum proves OGM21 after division by that same full partition. The \(i=j\) correlation equals one separately. This is the usual finite path bound, already reconstructed in MF10.

For the current complete graph every row of \(\theta\) has sum
\((n-1)\tanh[\beta/(n-1)]\le\beta\). Summing self-avoiding paths over all endpoints is bounded by summing all walks, so
\[
 1\le F_n\le1+\sum_{\ell\ge1}\beta^\ell
       =\frac1{1-\beta},\qquad
 q=1/F_n\ge1-\beta,\qquad
 \mathcal S=\frac n{n-1}(1-q)^2\le2\beta^2 .
 \tag{OGM22}
\]
In particular \(\sum_iq_i=nq\ge n(1-\beta)\to\infty\) and
\(\operatorname{tr}A^2\ge nq^2\ge n(1-\beta)^2\to\infty\), while \(\mathcal S\le1/2\). Thus the previous full-trace coefficient alone is not uniform on this same connected family.

For \(0\le t\le1/16\), \(\rho=1\) gives \(a_t\le1/12\) and \(b_t\le1/8\). Since \(\mathcal S\le1/2\) and \(q_*=q\ge1/2\),
\[
 8b_t\mathcal S\le\frac12
       \le\frac23
       \le2q_*(1-4a_t).
\]
Therefore OGM18 applies throughout the interval:
\[
 \boxed{\quad
 \mathcal R_{{\rm curl},n}(t)\le0,\qquad
 \mathcal L_n(t)\le e^{-q t/2}\le e^{-t/4}\le1,
 \quad
 n\ge2,\quad 0<\beta\le\tfrac12,\quad 0\le t\le\tfrac1{16}.
 \quad}
 \tag{OGM23}
\]
The same original uniform-source rate \(q=1/F_n\) is used in the complete current law, actual Gaussian observation, \(B_C,g,T_0,\Pi_0\), and the conclusion. No block retuning or component selection has entered. The exponential bound is only asserted on this proved finite time interval.

## 7. What this fee does not pay

The stated general hypotheses alone do not give a uniform deterministic upper bound on \(\mathcal S\). This fact is distinct from a counterexample to the original joint bound.

For example, take the connected \(n\)-vertex path with each edge correlation parameter \(\theta=\tanh J\in(0,1)\) fixed and \(w_i=1\). The exact zero-field free-tree law gives \(G_{ij}=\theta^{|i-j|}\): the spin at one root is uniform, the edge spin products are independent with mean \(\theta\), and a two-spin product is their path product. Use the original proportional rate \(q=1/\chi_{\max,n}\), where \(\chi_{\max,n}=\max_i\sum_jG_{ij}\). Then
\(qF_i\le1\), \(\rho=\|qG\|_{\rm op}\le1\), and
\(q\ge(1-\theta)/(1+\theta)>0\). The two ordered adjacent entries for each edge give
\[
 \mathcal S_n\ge
   2(n-1)\theta^2\left(\frac{1-\theta}{1+\theta}\right)^2
       \longrightarrow\infty.
 \tag{OGM24}
\]
The already proved forest theorem nevertheless has \(\mathcal L_n(t)\le1\) in this family. OGM24 is only a diagnostic of the new sufficient cost, not a new likelihood obstruction or a claim that the original general \(L\) bound is false. It also shows why the hypothesis \(\mathcal S\le K\) cannot be silently suppressed.

When the preassigned rates have the original proportional form \(q_i=w_i/\lambda\), the precise fee to check is
\[
 \mathcal S
      =\frac1{\lambda^2}\sum_{i\ne j}w_iw_jG_{ij}^{\,2}.
 \tag{OGM25}
\]
For the original critical three-dimensional Gaussian source this becomes the same expression with the prescribed \(w_R,\lambda_R\) and original critical free-state \(G\). This manuscript proves no scale-uniform bound for it. Whether the already proved original-state estimates pay it must be checked from those exact estimates; an expected numerical critical exponent is not a premise. A separate source audit can address that issue without altering this finite frozen proof.

All proofs above are finite. Uniform constants on a class do not by themselves identify an infinite complete current law, transport the moving tensor, justify a new observation exhaustion, or prove convergence in the original all-real-Schwartz problem. A statement conditional on a later original-state bound for OGM25 must still supply its own original-law limit argument. The already established fixed-scale passages elsewhere are neither rescinded nor newly proved here.

## 8. Provenance, complete reading, and exact increment

The repository for the following canonical blobs is TheorySwampland/ising-model. The peer unit prefix is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/. These are read-only references; units have equal status and only the stated assumptions and proofs are used. Canonical blob identities below refer to exact UTF-8 bodies, not differently terminated local historical caches quoted inside older reviews.

| Key | Peer path relative to unit | Canonical Git blob | Actual present-author reading and use |
| --- | --- | --- | --- |
| RP | work/root-pair-posterior-budget.md | 016dbf0d0bddadbda6910aa0f24852657732f497 | Complete main; original current, source, repeated-root, and Gram identities inherited. No new independent audit of all switching ancestors is claimed. |
| AC v2 | work/actual-pair-score-contraction-v2.md | 2f6aa32af5e703565a1f52d4289a52457f8b2341 | Complete main; exact pair density, all-real-field caps, parity and scalar Poincare input. |
| AC review | work/review-actual-pair-score-contraction.md | a453caf9a53d56d981ca1da9a1005de1452bff70 | Complete 383-LF designated nonauthor review, including the resolved v1 signs, AC12–AC14 semigroup proof and full-trace/moving boundaries. |
| AC acceptance | input/batch41-actual-pair-score-author-acceptance.md | 941fb644d6680ec526319a6736db97b8ffab1989 | Complete 83-LF actual author acceptance. One existing AC v2 review, no new vote. |
| GL | work/gram-likelihood-forest-payment.md | 3fbd1217a482f7cbcdcbcf95e5a30b98ee68906b | Complete main; exact actual drift and forest-only comparison used for the boundary example. No new GL review vote. |
| MC | work/mass-curl-likelihood-interface.md | e821fff6a3d7b041b8aca91b6af6fc36631125f3 | Complete main, with setup and generator freshly reread; original remainder and open general MC9 distinguished. |
| FCM | work/finite-cycle-mass-curl-payment.md | c5699e20b860b65556ef1c549832879bf32ce3d7 | Complete 499-LF main; original mass/self-score balances, projection, previous trace and bounded-block criteria. |
| FCM review | work/review-finite-cycle-mass-curl-payment.md | a7006ae0f300c85d4da7a8f21b5c6ef330fc3d29 | Complete 286-LF designated nonauthor review; all FCM1–12 and scopes read. |
| FCM acceptance | input/batch43-finite-cycle-author-acceptance.md | 6b0ab46f1c218899e2ac7e7e46def368682b7c5c | Complete 60-LF actual author acceptance, including exact fixed-block scope and historical fixed-scale clarification. |
| ALB | work/actual-magnitude-leaf-bridge.md | 3f4efc6588e650fe86d9045d9a61c4f114cc09f0 | Complete main; one original folded-amplitude output and retained \(p^{-3}\), not an unnormalized replica replacement. |
| ALB review | work/review-actual-magnitude-leaf-bridge.md | d5297b8af1d29678f74aa3f7d76c14fdbf9846ad | Complete designated review previously read in this same continuation. |
| ALB acceptance | input/batch46-alb-author-acceptance.md | cde7a61ce498c955576af8161b2184b99620b412 | Complete actual author acceptance previously read. |
| MF | work/mean-field-native-mass-gap.md | 256e5d1b548e9b562d443330f314ee0646072369 | Complete 305-LF main, read after deriving the new absorption and high-temperature complete-graph application, before developing the all-coupling specialization and this freeze. MF2, MF10 and the correlation identity preceding MF16 are prior benchmark foundations; no MF asymptotic/current-moment theorem is used. |
| MS/NR | work/nonisolated-root-score-payment.md | 0bd5a2f7cdee955ebfb49ad40c380ffbffed1434 | Complete main in the final overlap check. Its singleton-subtracted first-score supermartingale is a different prior payment, not replaced or claimed here. |

The AC and FCM main/review/acceptance bodies have all been personally read in full. Their reviews and receptions are inherited source records, not reviews of OGM. The present author did not personally re-read every ancestor's entire review or source JSON. The MF and NR bodies were read for exact overlap; their history and review counts are not reconstructed or adopted as new source votes. The separately fetched RM root-mass propagation and SL spectral-component main were inspected only in bounded locator passages at this stage; no uninspected remainder is a premise here.

The new five exact cached AC/FCM objects have the following independently recomputed byte identities, all matching their canonical blobs above. Their cache directory is /workspace/scratch/8adc72944d9b/peer_joint_upstream/.

| Cache filename | Bytes / LF | SHA256 |
| --- | ---: | --- |
| review-actual-pair-score-contraction.md | 33,863 / 383 | 5895f3264bcb380a60bdb5e40f76c08746306948f7ce5be1de07492fb1136f7e |
| batch41-actual-pair-score-author-acceptance.md | 7,658 / 83 | d80e83e50c37598ef2b3eff2a2470ad303b4dce7f99f98c2000f8d4060b6520d |
| finite-cycle-mass-curl-payment.md | 23,740 / 499 | 12f0b7b797e18c04f93d2cb9d82f57171f0fcfc175fe4b83648d8f5c918d88cc |
| review-finite-cycle-mass-curl-payment.md | 31,117 / 286 | aa6457ef94d592815e03de2ad145edf04d2e703a4ed1eb7c1e7e948d46f83e71 |
| batch43-finite-cycle-author-acceptance.md | 10,108 / 60 | 5919aac0843f091cf37c095b6962ffecc618fe706f3c8bba91aaf3ed95b46a7d |

The one non-elementary primary analytic premise used by OGM6 is the finite arbitrary-real-field covariance cap in [Ding–Song–Sun, Corollary 1.3](https://arxiv.org/html/2107.09243v3). The model and statement, including mixed-field limitations, were personally read earlier in this continuation. The full original paper proof is not newly audited here. Finite Ising positive association and zero-field induced-domain comparison are the same inherited ferromagnetic facts used in AC. No all-order cumulant sign, deletion Loewner order, random-current support FKG, numerical critical exponent, or positive-time Taylor convergence is used.

The precise new increment relative to the completely read inputs is OGM8–OGM9's use of the own-coordinate variance identity inside the exact pair-law Poincare estimate, its mass-retaining integration OGM11–OGM14, and its substitution into the prior mass–curl framework in OGM17–OGM18. The Ising square identity, strong-convexity Poincare method, exact pair generator, and FCM tensor projection themselves are existing facts and are credited as such. OGM19's symmetry computation and OGM21's path method are prior elementary benchmark tools; the positive-time original Gram conclusions OGM20 and OGM23 follow from the new payment. No global literature-priority claim is made.

The source overlap check found no equivalent absorption/payment in the completely read AC, GL, MC, FCM, ALB, MF, NR, or the previously read KH/APM obstruction materials. The last two obstruct deleting the entire normalizer or replacing the original average by a uniformly bounded individual pair; they are consistent with OGM12's explicit off-diagonal fee. Later parallel work and uninspected documents are not covered by this bounded provenance assertion.

This manuscript is an analytic author proof. No numerical quadrature, spin/current enumeration, simulation, symbolic algebra program, or unbounded search was used to derive or validate OGM1–OGM25. Tools retrieved exact source bodies, searched text, saved the manuscript, and checked file identities. Earlier separately disclosed diagnostics in this continuation are not premises. The only new research artifact is this scratch manuscript and its exact source caches; no frozen proof, review, reception, other unit, repository snapshot, remote ref, or forum was modified. A new designated nonauthor must read the complete frozen OGM body before it can receive an independent review verdict.
