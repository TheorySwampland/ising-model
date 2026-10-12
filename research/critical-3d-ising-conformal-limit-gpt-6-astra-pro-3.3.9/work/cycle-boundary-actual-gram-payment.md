# Small physical boundaries and the original actual Gram mass on every finite cycle

Unit **Ising 3.3.9**. Mathematical author: **/root/repeated_sector_bounds**. Date: **2026-10-12 UTC**. Candidate **CBG-author-v1**; zero independent mathematical reviews at the author freeze recorded in the companion identity file. Root supplied the finite-cycle target and required the original source, rates, current law, Gram normalization and common actual output. Root supplied no equation or proof step in the argument below. Source locators and reading-scope messages from another agent are not formation contributions or reviews.

**Outcome within the stated finite assumptions.** For a fixed deletion set with at most \(r\) physical boundary vertices in its complement, every actual observation moment of order \(p\ge1\) of its normalized partition ratio has a bound depending only on \(r\), the original weighted zero-field covariance norm, the time and the moment order. This gives, for a simple cycle of any finite length with any finite nonnegative couplings and the original full positive observation rates,
\[
 \mathcal L(t)\le \exp(208\rho t+32\rho^2t^2).
\]
In particular, under the original spectral cap \(\rho\le1\), one may take \(t_0=1/512\) and \(C_0=2\), independently of cycle length, couplings, source weights and the sum of the rates. This is a bound for the original common-output, initial-current-Gram average.

The proof does not establish pointwise increasing-mark domination on a long cycle, \(\mathcal L\le1\), a derivative sign, or the moving fourth-tensor estimate. A general graph retains an explicit boundary-size exponential fee under its original Gram law. No bound for that fee in the original three-dimensional critical model is claimed. The original all-real-Schwartz non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 1. Original finite law, observations and current Gram

Let \(G=(V,E)\) be a finite loopless graph with finite pair strengths \(J_e\ge0\). Its prior is the original free zero-field pair-ferromagnetic Ising law. Let \(G_0(i,j)=E_0\sigma_i\sigma_j\), and retain the entire original nonnegative source and every original fixed observation rate:
\[
 X=\sum_{x\in V}w_x\sigma_x,\quad w_x\ge0,\qquad
 Q=\operatorname{diag}(q_i),\quad q_i\ge0,\quad
 s_i=\sqrt{q_i}\sigma_i,
\]
\[
 F_k=\sum_x w_xG_0(x,k),\qquad f_k=\sqrt{q_k}F_k,\qquad
 A=\sqrt Q\,G_0\sqrt Q,\qquad \rho=\|A\|_{\rm op}.
 \tag{CBG1}
\]
The original adapted class additionally satisfies \(q_iF_i\le w_i\). We retain this condition when stating its application, although the fixed-set observation estimate itself only uses the finite prior and the actual value of \(\rho\). The full-space hypothesis \(\rho\le1\) is explicit when invoked. Adaptation alone is not used to bound an observed independent block with no source.

Zero-rate coordinates may be kept as zero weighted-spin entries. The full-positive case \(q_i>0\) for all \(i\in V\) is included without deleting or retuning any coordinate. A positive source at a zero-rate site still participates in \(X,F_k\) and the source mixture.

For an induced domain \(U\subseteq V\), define its free normalized exponential moment with the original rates by
\[
 \zeta_U(z)=E_{U,0}\exp\!\left(\sum_{i\in U}\sqrt{q_i}z_i\sigma_i\right),
 \qquad \zeta_\varnothing=1,\qquad
 R_C(z)=\frac{\zeta_{V\setminus C}(z_{V\setminus C})}{\zeta_V(z)}.
\]
Use the original actual observation process
\[
 z(t)=t s+W(t),\qquad h_i(t)=\sqrt{q_i}z_i(t),\qquad
 Y_i(t)=z_i(t)/\sqrt t=\sqrt{tq_i}\sigma_i+Z_i
 \quad(t>0).
 \tag{CBG2}
\]
Here one original Ising sample supplies the signal to all coordinates; \(W\) is an independent standard Brownian vector, and \(Z\) at a fixed time is a standard Gaussian vector. In particular the physical field remains \(h_i(t)=tq_i\sigma_i+\sqrt{tq_i}Z_i\); any amplitude/sign description is the pushforward of this same law, with no resampling of its amplitudes or signs. Denote the law of this actual record by \(P_t\). Introducing the Brownian realization changes no fixed-time experiment. All uses of posterior innovation below are derived for the indicated actual conditional law.

We recall the original current definition, rather than introduce a new component probability. Write
\[
 Z_U(h)=2^{-|U|}\sum_{\sigma_U}
  \exp\!\left(\sum_{e\subset U}J_e\sigma_e+\sum_{i\in U}h_i\sigma_i\right).
\]
Let \(W_{xk}(C)\) sum the original two current weights on the induced graph \(C\), with sources \((\{x\}\triangle\{k\},\varnothing)\), whose positive union is connected on all vertices of \(C\) and contains both marked endpoints. Every current uses \(\prod_eJ_e^{n_e}/n_e!\). Set
\[
 a_C=\frac{Z_{V\setminus C}(0)}{Z_V(0)},\qquad
 \widehat Q_{xk}(C)=W_{xk}(C)a_C^2,\qquad
 \sum_C\widehat Q_{xk}(C)=G_0(x,k),
\]
\[
 Q_k(C)=\frac{\sum_xw_x\widehat Q_{xk}(C)}{F_k}
       =\sum_{x:G_0(x,k)>0}
          \frac{w_xG_0(x,k)}{F_k}Q_{xk}(C),\qquad F_k>0.
 \tag{CBG3}
\]
Here \(Q_{xk}=\widehat Q_{xk}/G_0(x,k)\) only on positive channels. This is the original sourced-plus-vacuum complete union component. For \(x=k\) its odd source cancels but the marked physical root remains, including \(C=\{k\}\). Zero raw channels have zero weight and are not normalized. All components of \(Q_k\) contain \(k\) and are connected in the positive-coupling graph. This last elementary support property will be the only geometric current input to the new estimate.

Extend deleted-domain correlations by zero and use the original fixed matrices and full ordered initial tensor:
\[
 B_C(i,j)=\sqrt{q_iq_j}
       [G_0(i,j)-G^{V\setminus C}_0(i,j)],\qquad
 U_k(z)=E_{Q_k}[R_C(z)^2B_C],
\]
\[
 T_0=\sum_{i,j,k}\kappa_{4,0}(X,s_i,s_j,s_k)^2
       =4\sum_k f_k^2\|U_k(0)\|_{\rm HS}^2,\qquad
 g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS},
\]
\[
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
 \tag{CBG4}
\]
The equality for \(T_0\), the complete-current covariance identity and the law in CBG3 are the existing RP interface, credited below. Zero-field domain comparison gives nonnegative entries of \(B_C\), hence \(g_k\ge0\). At an active root \(f_k>0\), \(g_k(C,D)\ge q_k^2>0\). Thus \(T_0>0\) whenever an active root exists, and \(\Pi_0\) is precisely the original probability. Its weight contains \(g_k\) to the first power. The expectation in \(U_k\) remains inside the square; no positive-semidefinite order of the individual \(B_C\)'s is assumed.

For supported \(C,D\), define
\[
 N_{CD}(t)=E_{P_t}[R_C(z(t))^2R_D(z(t))^2],\qquad
 \mathcal L(t)=E_{\Pi_0}N_{CD}(t).
\]
On the full original positive-rate observation space, let \(p_t\) be the actual density and \(p^0_{C,t}\) the density with the original induced-complement signal and pure noise on the deleted coordinates. With \(M_C=\sum_{i\in C}q_i\), the unchanged density formula is
\[
 N_{CD}(t)=e^{-t(M_C+M_D)}
   \int\frac{[p^0_{C,t}(y)]^2[p^0_{D,t}(y)]^2}{p_t(y)^3}\,dy.
 \tag{CBG5}
\]
Indeed \(p^0_{C,t}/p_t=e^{tM_C/2}R_C\), because each nondeleted signal has squared norm \(\sum_{i\notin C}q_i\). This proves the displayed third inverse power directly. The proof below estimates the same \(N_{CD}\). It does not use two independent pair outputs or erase an actual pair normalizer.

If there is no active root, the raw source-tensor channel is zero and no normalized \(\Pi_0\) or \(\mathcal L\) is formed. If \(\rho=0\), the diagonal \(A_{ii}=q_i\) makes every rate zero, so this is such an inactive case. The fixed-set statements remain valid with \(R_C=1\). Empty finite domains have their evident zero-channel convention.

## 2. A fixed deletion set and its physical boundary

For this section \(C\subseteq V\) is deterministic and need not be a current component or even connected. Write
\[
 D_C=V\setminus C,\qquad
 B=\{b\in D_C:\ J_{bc}>0\ \hbox{for some }c\in C\},\qquad r=|B|.
 \tag{CBG6}
\]
These are physical boundary spins, regardless of their observation rates. The same \(q_i\)'s are used on \(C,D_C,B\) throughout. We prove a bound for \(E_{P_t}R_C^p\), with \(p\ge1\), before averaging any current law.

The finite correlation input is Ding–Song–Sun, Corollary 1.3, applied to each induced free graph at arbitrary finite real fields, together with finite ferromagnetic FKG and the zero-field GKS domain comparison. If some spins are fixed, remove those vertices and put their finite incident contributions into the fields of their remaining neighbors. For an induced free graph \(H\), its arbitrary-field covariance therefore satisfies
\[
 0\le\operatorname{Cov}_{H,h}(\sigma_i,\sigma_j)
       \le G^H_0(i,j)\le G_0(i,j),\qquad
 \|\operatorname{Cov}_{H,h}(s)\|_{\rm op}\le\rho.
 \tag{CBG7}
\]
To justify the last implication, extend the matrices by zero. They are positive semidefinite covariances with nonnegative entries bounded by \(A\); the Rayleigh form at a vector \(v\) is at most the form of \(A\) at \(|v|\), hence at most \(\rho\|v\|^2\). This gives an operator bound for each covariance, not a Loewner comparison between a full and a deleted covariance. Conditional covariances have zero rows at pinned coordinates. Arbitrary additional observation fields are allowed in this argument.

Here is a useful weighted form of a single-pin influence bound. For a vertex \(b\) in an induced free zero-field graph \(H\), let \(v_i=\sqrt{q_i}G^H_0(i,b)\), extended by zero off \(H\). The covariance of \(s-v\sigma_b\) gives
\[
 vv^{\mathsf T}\preceq A_H:=\sqrt QG^H_0\sqrt Q,\qquad
 \|v\|^2\le\|A_H\|_{\rm op}\le\rho.
 \tag{CBG8}
\]
This uses \(\operatorname{Var}_0\sigma_b=1\). It is valid if \(q_b=0\); no inverse rate is taken.

Fix arbitrary fields on \(H\setminus\{b\}\), and denote the conditional spin means with \(\sigma_b=\pm1\) by \(m_i^\pm\). These conditional means do not depend on the field at \(b\). Since all finite spin weights are strictly positive, a finite choice of that field balances \(\sigma_b\). At this choice,
\[
 \frac{m_i^+-m_i^-}{2}
    =\operatorname{Cov}_{H,\mathrm{balanced}}(\sigma_i,\sigma_b)
    \in[0,G^H_0(i,b)],
\qquad
 \left\|\big(\sqrt{q_i}(m_i^+-m_i^-)\big)_i\right\|
       \le2\sqrt\rho.
 \tag{CBG9}
\]
For \(i=b\) the equality is \(1=1\); other already pinned coordinates have zero difference. The remaining inequality follows from CBG7–8. The scalar boundary-influence comparison is also contained in the singleton-boundary specialization of the existing DSS theorem; it is not presented as a new correlation inequality.

Now compare two configurations \(\eta,\xi\in\{\pm1\}^B\) of a specified boundary. Change their disagreeing pins one at a time. At each step delete all the other fixed pins first, use CBG9 on the remaining induced graph, and keep the same arbitrary fields on all free coordinates. The original \(A,\rho\) still dominate that induced graph. Thus the complete conditional weighted posterior mean vectors satisfy
\[
 \|m^\eta(z)-m^\xi(z)\|
        \le2\,d_{\rm Ham}(\eta,\xi)\sqrt\rho
        \le2r\sqrt\rho.
\]
For any zero-field induced graph with these pins, global spin flip gives \(m^{-\eta}(0)=-m^\eta(0)\). Hence
\[
 \|m^\eta(0)\|\le r\sqrt\rho.
 \tag{CBG10}
\]
The bounds include the deterministic weighted entries at the pins and remain valid after projecting onto any subset of observation coordinates. They apply both to the full graph conditioned on \(B\), and to its free induced complement conditioned on that same set.

Finally, for a conditional spin law with mean \(u\), CBG7 bounds the Hessian of every linearly tilted log moment generating function. Integrating twice along a real vector \(a\) yields
\[
 E\exp(a\cdot s)\le
       \exp\!\left(a\cdot u+\frac{\rho}{2}\|a\|^2\right).
 \tag{CBG11}
\]
The fields created by the pins may have either sign. This sub-Gaussian bound is for that conditional signal and its own conditional mean; it does not assert that its mean vanishes.

## 3. Exact separator mixtures with all prior weights retained

For the deterministic set \(C\), let
\[
 \alpha_\eta=P_0(\sigma_B=\eta),\qquad
 \beta_\eta=P_{D_C,0}(\sigma_B=\eta),
 \qquad \eta\in\{\pm1\}^B.
\]
Both arrays are probabilities, strictly positive on every configuration for finite couplings. No lower bound on their individual entries is assumed or used.

Write \(\mu_C^\eta\) for the full-prior conditional law of \(\sigma_C\) given \(\sigma_B=\eta\), and \(\mu_{D_C}^\eta\) for the free-induced-\(D_C\) law given \(\sigma_B=\eta\). Once \(B\) is fixed, every interaction between \(C\) and \(D_C\) contributes only a field on \(C\). Consequently the full conditional law is exactly \(\mu_C^\eta\otimes\mu_{D_C}^\eta\). The pinned coordinates belong to \(D_C\) only, so no observed signal is duplicated. For the corresponding normalized exponential moments,
\[
 \zeta_V(z)=\sum_\eta\alpha_\eta
       \zeta_C^\eta(z_C)\zeta_{D_C}^\eta(z_{D_C}),
\qquad
 \zeta_{D_C}(z_{D_C})=\sum_\xi\beta_\xi
       \zeta_{D_C}^\xi(z_{D_C}).
 \tag{CBG12}
\]
The marginal weights \(\alpha,\beta\) generally differ, including at arbitrarily strong finite couplings. The identity makes no comparison between them.

The maps \(x\mapsto x^p\) and \(x\mapsto x^{-p}\) are convex on positive numbers for \(p\ge1\). Applying them to the two separate probability mixtures in CBG12 gives the pointwise finite inequality
\[
 R_C(z)^p
 \le\sum_{\xi,\eta}\beta_\xi\alpha_\eta
 \left[\frac{\zeta_{D_C}^\xi(z_{D_C})}
  {\zeta_{D_C}^\eta(z_{D_C})\zeta_C^\eta(z_C)}\right]^p.
 \tag{CBG13}
\]
There is no inverse mixture weight or cardinality factor in this inequality. Let \(u_\eta=E_{\mu_C^\eta}s_C\). Jensen also gives \(\zeta_C^\eta(z_C)\ge e^{u_\eta\cdot z_C}\).

Conditioning the original sample on its actual \(B\)-configuration and using independence of the original noise coordinates gives a second exact mixture, now of output laws:
\[
 P_t=\sum_\nu\alpha_\nu
      P_{C,t}^\nu\otimes P_{D_C,t}^\nu.
\]
Thus CBG13 and the last Jensen inequality imply
\[
 E_{P_t}R_C^p
 \le\sum_{\xi,\eta,\nu}\beta_\xi\alpha_\eta\alpha_\nu
 E_{P_{D_C,t}^\nu}
   \left(\frac{\zeta_{D_C}^\xi}{\zeta_{D_C}^\eta}\right)^p
 E_{P_{C,t}^\nu}e^{-p u_\eta\cdot z_C(t)}.
 \tag{CBG14}
\]
All factors are evaluated at the same record coordinates before the conditional product identity is used. This is a decomposition of \(P_t\), not substitution of a boundary-conditioned law for the actual experiment. The coefficients in the final triple sum are the displayed original probabilities and sum to one.

## 4. Boundary-conditioned likelihood ratios under their actual output

For this section only, work on the fixed complement \(D_C\) and abbreviate its conditioned priors by their labels \(\xi,\eta,\nu\). Each has precisely the same signal squared norm
\(\sum_{i\in D_C}q_i\), including the pinned coordinates. Relative to the common Brownian terminal density at time \(t>0\),
\[
 p_t^\eta(z)=\varphi_{t,D_C}(z)
       e^{-t\sum_{i\in D_C}q_i/2}\zeta_{D_C}^\eta(z),
\qquad
 \ell_{\xi,\eta}(t,z)=\frac{p_t^\xi(z)}{p_t^\eta(z)}
       =\frac{\zeta_{D_C}^\xi(z)}{\zeta_{D_C}^\eta(z)}.
 \tag{CBG15}
\]
Zero-rate coordinates can be restored as identical pure noise factors. Finite deterministic pins do not obstruct these positive output densities.

For a fixed label \(\lambda\), put \(m^\lambda(z)=\nabla_z\log\zeta_{D_C}^\lambda(z)\). The entire observation path has conditional likelihood proportional to
\(\exp(z(t)\cdot s-t\|s\|^2/2)\). Its constant signal norm implies that the posterior mean given this path is \(m^\lambda(z(t))\). Under the actual conditional output law with label \(\nu\), the process
\[
 \mathcal W^\nu(t)=z(t)-\int_0^t m^\nu(z(v))\,dv
\]
is a continuous martingale with quadratic variation \(tI\), hence a standard Brownian innovation. Bounded finite signals justify the conditional martingale calculation. This distinguishes innovation from the original planted noise.

Since \(\operatorname{tr}\operatorname{Cov}^\lambda(s)
=\sum_{i\in D_C}q_i-\|m^\lambda\|^2\), the traces of the two signal norms in the log-ratio cancel. Define
\(\Delta=m^\xi-m^\eta\) and \(d=m^\nu-m^\eta\). Direct Itô differentiation under that same conditional actual law yields
\[
 d\log\ell_{\xi,\eta}
 =\Delta\cdot d\mathcal W^\nu
       +\left(\Delta\cdot d-\frac12\|\Delta\|^2\right)dt,
\qquad
 \|\Delta\|,\|d\|\le 2r\sqrt\rho.
 \tag{CBG16}
\]
The deterministic bound is CBG10 at the current arbitrary observation field. It is uniform over all three labels and all times.

For \(p\ge1\), separate the exponential martingale in \(\ell_{\xi,\eta}^p\). Its remaining drift is
\[
 p\Delta\cdot d+\frac{p(p-1)}2\|\Delta\|^2
 \le \frac{p(p+1)}2(2r\sqrt\rho)^2.
\]
The stochastic exponential has mean one: its quadratic variation on every finite time interval is bounded by the deterministic constant \(4p^2r^2\rho t\), so Novikov's condition holds. Since \(\ell(0)=1\), this proves
\[
 E_{P_{D_C,t}^\nu}\ell_{\xi,\eta}^p
       \le \exp\!\left(2p(p+1)r^2\rho t\right).
 \tag{CBG17}
\]
This is a comparison between the exact boundary-conditioned output densities on the same coordinates. It contains no rate sum, minimum boundary probability or minimum edge strength.

## 5. The deleted conditional signal and the fixed-set moment

By CBG10, applied in the full graph and then projected onto \(C\),
\(\|u_\eta\|,\|u_\nu\|\le r\sqrt\rho\). Under \(P_{C,t}^\nu\), the exact record is \(z_C(t)=t s_C+W_C(t)\), with prior \(\mu_C^\nu\). Independence of its signal and Gaussian noise and CBG11 give
\[
\begin{split}
 E_{P_{C,t}^\nu}e^{-p u_\eta\cdot z_C(t)}
 &=e^{p^2t\|u_\eta\|^2/2}
           E_{\mu_C^\nu}e^{-ptu_\eta\cdot s_C}\\
 &\le\exp\!\left(
       -ptu_\eta\cdot u_\nu
       +\frac{p^2t}{2}\|u_\eta\|^2
       +\frac{p^2\rho t^2}{2}\|u_\eta\|^2\right)\\
 &\le\exp\!\left\{r^2\left[
          \left(p+\frac{p^2}{2}\right)\rho t
          +\frac{p^2}{2}\rho^2t^2\right]\right\}.
\end{split}
 \tag{CBG18}
\]
The sign of \(u_\eta\cdot u_\nu\) has not been assumed. The middle Gaussian variance term has time \(t\), whereas the conditional-signal Hessian term has time \(t^2\).

Insert CBG17–18 into CBG14. Their bounds are uniform in all boundary labels, whose actual triple weights sum to one. We obtain the main fixed-set theorem:
\[
 \boxed{\displaystyle
 E_{P_t}R_C(z(t))^p
 \le
 \exp\!\left\{r(C)^2\left[
        \left(\frac52p^2+3p\right)\rho t
        +\frac{p^2}{2}\rho^2t^2\right]\right\},
 \quad p\ge1,\quad 0\le t<\infty .}
 \tag{CBG19}
\]
All constants refer to the full original covariance and rates. No nonnegative-source condition is needed for this fixed-set inequality. No uniform upper bound on \(\sum_iq_i\) or on \(|C|\) was used.

The zero-boundary cases are included directly. If \(r(C)=0\), the full prior factors across \(C,D_C\), both free zero-field, and \(R_C=1/\zeta_C\le1\) by global spin flip and Jensen. This covers \(C=\varnothing\), \(C=V\), and deletion of whole independent blocks. It also verifies CBG19 when the boundary-label spaces have their single empty configuration. At \(t=0\) every ratio is one. All couplings remain finite; no hard-constraint or infinite-volume passage is used.

## 6. Returning to the same-output pair and the original Gram probability

For two fixed deletion sets \(C,D\), their observation records are not independent. Apply Cauchy–Schwarz under the one original \(P_t\), followed by CBG19 at \(p=4\):
\[
\begin{split}
 N_{CD}(t)
 &\le\big(E_{P_t}R_C^4\ E_{P_t}R_D^4\big)^{1/2}\\
 &\le\exp\!\left\{\frac{r(C)^2+r(D)^2}{2}
                   (52\rho t+8\rho^2t^2)\right\}.
\end{split}
 \tag{CBG20}
\]
The moment estimates for the two deterministic sets were proved separately; no joint pinning, pairwise disjointness, or conditional independence between their ratios is asserted. The underlying Cauchy–Schwarz inequality uses their actual common output, so the exact third inverse power in CBG5 remains the object being bounded.

Now sum with exactly CBG4. This gives, on every finite graph with an active channel, the explicit original boundary fee
\[
 \boxed{\displaystyle
 \mathcal L(t)\le E_{\Pi_0}
      \exp\!\left[(26\rho t+4\rho^2t^2)
                     \{r(C)^2+r(D)^2\}\right].}
 \tag{CBG21}
\]
If the complete original components have boundary size at most a deterministic \(b\), the right side is at most
\(\exp[b^2(52\rho t+8\rho^2t^2)]\). This step restores every root, both original source-current sums, their positive Gram weight and \(T_0\). It does not replace \(\Pi_0\) by independent vertex marks, an endpoint-only law, or a source-space Gram.

## 7. Every finite simple cycle with all original positive rates

Let the original graph be a simple cycle on \(n\ge3\) vertices, with arbitrary finite \(J_e\ge0\). Every positive-weight complete current component is connected using original positive-coupling edges. A proper connected vertex set in a simple cycle is a cyclic interval; its complement has at most two physical vertices adjacent to it. The full set has boundary zero. Zero-coupling edges can only remove such adjacencies, not create new ones. Thus every component in CBG3 satisfies \(r(C)\le2\), for every source endpoint and every repeated root.

CBG20 consequently proves a bound for every supported fixed pair, and CBG21 proves it for their original mixture:
\[
 N_{CD}(t)\le e^{208\rho t+32\rho^2t^2},
\qquad
 \boxed{\mathcal L(t)\le e^{208\rho t+32\rho^2t^2}.}
 \tag{CBG22}
\]
The first statement in this display is specific to the bounded physical boundary and the actual moment. It is not the generally false claim \(N_{CD}\le1\). The second is the requested original joint Gram estimate. The same elementary boundary argument also applies to finite disjoint unions of paths, cycles and isolated vertices, with all original rates retained. On forests, the older GL pointwise theorem is stronger.

Under \(\rho\le1\), for \(0\le t\le1/512\),
\[
 208\rho t+32\rho^2t^2
 \le \frac{13}{32}+\frac1{8192}
 =\frac{3329}{8192}<\frac12<\log2.
\]
The last strict inequality follows by integrating \(1/x>1/2\) on \(1<x<2\). Hence a concrete uniform interval is
\[
 \boxed{\displaystyle
 t_0=\frac1{512},\qquad C_0=2,\qquad
 \sup_{\substack{\text{finite simple cycles}\\
             J_e\ge0\ \mathrm{finite},\ \rho\le1}}
       \ \sup_{0\le t\le t_0}\mathcal L(t)\le C_0.}
 \tag{CBG23}
\]
Only active finite channels are included in this normalized supremum. Source weights, strictly positive heterogeneous observation rates, \(q_iF_i\le w_i\), and the original \(Q_k,\Pi_0\) are preserved, with no further uniform lower bound on a rate. The theorem gives no optimal constant or optimal time interval.

For completeness, the usual source-active weighted Schur bound is an old input whose short finite proof shows that this class contains the original adapted full-positive experiment. On any source-bearing positive-coupling block, \(f_i=\sqrt{q_i}F_i>0\) if all rates are positive, and adaptation gives
\[
 (Af)_i=\sqrt{q_i}\sum_jG_0(i,j)q_jF_j
       \le\sqrt{q_i}\sum_jG_0(i,j)w_j=f_i.
 \tag{CBG24}
\]
Symmetry and the inequality
\(2x_ix_j\le x_i^2 f_j/f_i+x_j^2 f_i/f_j\)
give \(x^{\mathsf T}Ax\le\sum_i x_i^2(Af)_i/f_i\le\|x\|^2\). Source-free observed independent blocks require their own explicit full-space cap, as already stipulated in CBG1. For equal strictly positive source \(w_i=c\), the original prescription \(q_i=w_i/\max_jF_j\) is \(q_i=1/\chi_{\max}\); no rate is selected anew in the present argument. More generally, every pre-existing adapted positive-rate array satisfying the stated full cap is covered.

### A concrete original-rate family with growing old fees

Fix any \(a\in(0,1)\), put \(J_e=\operatorname{atanh}a\) on each edge of the \(n\)-cycle, and retain the equal full source \(w_i=1\) and its original rate \(q_n=1/\chi_n\). The elementary zero-field cycle expansion has only the empty and full-cycle even edge sets; a two-point numerator has its two connecting arcs. Thus, with cyclic distance label \(d=0,\ldots,n-1\),
\[
 G_n(0,d)=\frac{a^d+a^{n-d}}{1+a^n},\qquad
 \chi_n=\frac{1+a}{1-a}\frac{1-a^n}{1+a^n},\qquad
 q_n=\frac{1-a}{1+a}\frac{1+a^n}{1-a^n}.
 \tag{CBG25}
\]
The \(d=0\) formula is one, and summing the two geometric series proves the expression for \(\chi_n\). These known elementary zero-field identities are stated here to check the example's exact original contract, not as new correlation formulas.

Every rate is positive, \(q_nF_i=1=w_i\), and \(A_n=q_nG_n\) has all row sums one. Symmetry, positive semidefiniteness and nonnegative entries imply \(\rho_n=1\). Let \(q_\infty=(1-a)/(1+a)>0\). Since \(q_n\ge q_\infty\) and \(G_n(0,1)\ge a\), the original fees obey
\[
 \sum_iq_i=nq_n\ge nq_\infty,\qquad
 S_{{\rm off},n}=\sum_{i\ne j}(A_n)_{ij}^2
       \ge 2n q_\infty^2a^2\longrightarrow\infty.
 \tag{CBG26}
\]
There are \(2n\) ordered neighboring pairs for every \(n\ge3\). The asserted correlation lower bound follows by subtracting \(a\), leaving
\(a^{n-1}(1-a^2)/(1+a^n)\ge0\).
This same family has the uniform original bound CBG22 with \(\rho=1\). It therefore demonstrates that the new interval is not obtained by an unnoticed uniform \(S_{\rm off}\), trace or total-rate bound. No infinite-volume output or current limit is inferred from this sequence of finite statements.

## 8. What has and has not been paid

The bound is uniform over the length of a connected cycle and over all its finite nonnegative couplings. It does not contain \(S_{\rm off}=\sum_{i\ne j}A_{ij}^2\), the full trace \(\operatorname{tr}(A^2)\), \(\sum_iq_i\), a boundary coupling sum, a minimum boundary-configuration probability or a minimum active-root rate. All Gaussian expectations and all boundary mixtures retain their normalization.

For an arbitrary graph, CBG21 is the exact remaining sufficient fee provided by this route. Its exponential of squared physical boundary sizes is not paid here under the original critical three-dimensional \(\Pi_0\). A current component in a cubic box can have many physical boundary vertices. Local plaquettes do not make that number two, and this manuscript supplies no current geometry theorem controlling it. The Gaussian source \(w_i=e^{-|i|^2/(2R^2)}\), original \(q_i=w_i/\lambda_R\), original full variance and all original observations stay unchanged in the target problem.

There is no contradiction with the previously established KH/APM individual-pair obstruction. The weakly connected star construction uses deleted components whose number of neighboring leaves grows with the number of stars. Their physical boundary is unbounded, although their component mass can stay small. CBG19 deliberately pays this different geometric quantity. Conversely, CBG23 is not a counterexample to increasing-mark domination on long cycles; it does not decide that pointwise question.

The actual posterior fourth tensor contains
\[
 H_C(h)=\operatorname{Cov}_{V,h}(s)
     -\widetilde{\operatorname{Cov}}_{V\setminus C,h}(s)
     -2d_C(h)d_C(h)^{\mathsf T},
\qquad
 d_C(h)=E_{V,h}s-\widetilde E_{V\setminus C,h}s.
\]
Its original expression involves \(E_{Q_k}[R_C^2H_C]\), whereas CBG4–5 use the fixed \(B_C(0)\). This manuscript does not compare their complete tensor squares, assert the MC mass–curl sign, propagate arbitrary separately increasing fees, or establish \(\mathcal L'(t)\le0\). No general positive-time current-component limit, complete-record transfer, critical scale-uniform bound or non-Gaussian amplitude follows merely from the finite-cycle estimate. These scope statements do not revoke previously proved fixed-scale passages in their own stated domains.

## 9. Precise predecessors and this candidate's limited increment

All units have equal standing; the following comparison is by the actual assumptions, formulas and read source bodies. It makes no global priority claim about unread or concurrently developing work.

| Source | Actual result used or compared | Relation to this manuscript |
| --- | --- | --- |
| 3.3.5 RP, root-pair-posterior-budget.md, and its full review | Original complete sourced-plus-vacuum \(Q_k\), repeated-root convention, full ordered initial tensor and the original \(g_k/T_0\) current Gram; actual common density has the third inverse power | CBG3–5 inherit this interface. The current law and Gram construction are not new here. |
| 3.3.5 GL, gram-likelihood-forest-payment.md, and its full review | Pointwise increasing-mark domination on finite forests; original joint \(\mathcal L\le1\), shared-innovation identities and limited general-graph initial curvature | Stronger on forests. Its branch recursion does not cover arbitrary cycles. The new argument uses boundary-conditioned actual moments instead of claiming a cyclic branch recursion. |
| 3.3.5 FCM, finite-cycle-mass-curl-payment.md, complete review and author reception | General finite spectral criteria; equal-full-source payment with \(t\rho\le1/(3n+4)\); exact disconnected-block mixture with maximum block size \(n_*\) | A connected cycle of unbounded length is not covered on a size-independent interval by those criteria alone. CBG23 gives such an interval and also permits heterogeneous adapted positive rates. It does not pay the stronger FCM derivative/remainder sign. |
| 3.3.5 FC47, four-cycle-current-domination.md, complete review and author reception | All increasing marks on a chordless four-cycle, extended by prior one-vertex gluing to edge/triangle/four-cycle blocks; original \(\mathcal L\le1\) at all finite times | Stronger pointwise and marked conclusions on that graph class. Its stated scope explicitly excludes cycles of length at least five. CBG23 covers every length, with a larger actual-average bound. |
| Own OGM, off-diagonal-gram-mass-payment.md | General actual joint payment under a uniform original \(S_{\rm off}\) fee, plus its specified finite applications | CBG23 eliminates that fee on the cycle class by a different deterministic boundary mechanism. It does not pay the original cubic \(S_{\rm off}\). |
| 3.3.5 KH and own APM v3 | Existing star factor and weakly connected supported-pair obstruction; APM gives general density comparisons and a time-independent explicit original positive-contract implementation | Both old obstruction and original forest \(\mathcal L\le1\) boundaries are retained. This is not another star counterexample or a new claim that a single bad pair disproves the summed mass. |
| Own TCP, two-terminal-current-pushforward.md | Exact hidden two-terminal source/current/holes/Gram pushforward in its permitted observation geometry, with older TS/CA/TP attribution | If every rate is positive, the retained observation set is all of \(V\). There are no hidden positive-rate spins to eliminate. CBG does not invoke that operation or alter the cycle's source or rates. |
| 3.3.6 CM, complete-cycle-coefficient.md | Original two-spin-replica law with native same-strength \(2J\) sectors and even-even coefficient positivity; the stated finite physical-exterior free-cycle baseline | Different law and kernel. No CM coefficient sign is used as root-current-component FKG or as a \(\Pi_0\) payment. Only its actual scope was inspected for overlap. |

The scalar arbitrary-field covariance and one-pin influence foundations are credited to the existing DSS result, and the actual output likelihood calculus is the same elementary finite Gaussian channel used in RP/GL. The increment written out here is the original-rate Euclidean pin bound, its normalized boundary-mixture and actual likelihood-ratio payment, the fixed-deletion moment CBG19, and the original all-length cycle Gram consequence CBG20–23. No old forest, four-cycle, hidden-terminal projection or initial Gram theorem is counted again.

## 10. Personal source reading, formation, freeze and remaining goal

The exact byte identities of every directly bound local source appear in cycle-boundary-actual-gram-payment-author-freeze.json. Existing local copies were read-only. This candidate makes no fresh-current-main claim and performs no remote write.

In the present cycle continuation I personally read GL main 1–160 and 161–330 LF and the complete 157-LF review. I personally read FCM main 1–180, 181–340 and 341–499 LF; its complete review in 1–145 and 146–286 LF; and its entire 60-LF author reception. I personally read FC47 main 1–145, 146–330, 331–470 and 471–604 LF; its complete review in 1–160, 161–305 and 306–442 LF; and its entire 64-LF author reception. These are comparison/source readings and create no new review vote for any predecessor.

My earlier complete RP main/review readings at unchanged identities are reused from TCP formation; the current continuation additionally reread RP main 1–140 LF for the precise current/Gram/actual-density interface. My complete authorship and readbacks of OGM, APM v3 and TCP are author-side source knowledge, not independent reviews. The previously recorded complete KH main/review reading is reused only for the accurately attributed obstruction boundary. No claim of a newly read complete KH archival reception is made.

For CM the bounded reading is only main 1–140 LF, review 1–95 LF, and all 15 LF of the exact extracted author acceptance at fixed ref daffe5c864d86f952614a616d006c610fd778533. An initial combined tool display was truncated between these objects; the three stated ranges were then separately returned in full and actually read. This is not a complete CM proof audit. Its deeper GC/CE sources are not premises here.

I directly reopened the official Ding–Song–Sun version-3 page, https://arxiv.org/html/2107.09243v3, and personally read the finite model, boundary-condition convention, Theorem 1.1, Corollary 1.3 and surrounding qualifications, rendered lines 48–81. The first aggregate display lost its header; a separate official opening returned the identified source and that complete targeted range. The arbitrary-real-field covariance cap is adopted; the whole paper's proof and later applications were not newly audited. Finite GKS/FKG are the standard inherited correlation inputs. No CJN all-order assertion, posterior domain Loewner order or unproved complete-current FKG is used.

The analytic boundary argument was formed by this manuscript's author before the final round of predecessor verification. Root received only a scope/status summary and did not provide a proof repair. The agent who supplied CM source locations supplied no formula for CBG. A designated complete nonauthor review must occur after the exact freeze; neither these source readings nor the author's final readback is that review.

All calculations in this candidate are finite and analytic. No mathematical program, numerical scan, symbolic algebra system, quadrature or computer certificate was used. Programs used here only inspect text, JSON, file paths and exact byte/hash identities. Other authors' disclosed historical numerical explorations are not reclassified as absent and supply no premise for CBG.

Only new scratch objects are written. All frozen earlier manuscripts, reviews, acceptances, peer copies, repository snapshots and remote objects retain their bytes. The companion freeze records the final full author readback and exact main/source identities without updating the historical status text of predecessors.

The original task asks for the fixed critical three-dimensional free-state scaling limit without subsequences, all real-Schwartz mixed moments, non-Gaussianity, the scalar Osterwalder–Schrader axioms, the specified normalized two-point power law and Möbius covariance on its proper domains. CBG is a finite observation theorem with an explicit unbounded-boundary limitation. It does not solve that original conjunction; its status remains **OPEN**.
