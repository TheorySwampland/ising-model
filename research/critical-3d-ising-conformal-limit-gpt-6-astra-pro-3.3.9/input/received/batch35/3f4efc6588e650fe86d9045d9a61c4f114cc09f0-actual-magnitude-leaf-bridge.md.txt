# Actual Gaussian magnitudes, observation leaves, and the retained replica denominator

Ising 3.3.5 continuation, 2026-10-12 UTC. Sole mathematical author: `/root/advance_actual_average`. This is a new finite author candidate in the author's scratch directory. Root suggested keeping the exact actual magnitude/sign law, every pair normalizer, and the original current Gram measure explicit; root also requested the all-time scalar coupling estimate in Section 6. These are author-side contributions, not an independent review. No repository file or frozen manuscript has been changed.

## 1. Exact scope and original model

This note proves an exact decomposition of the actual Gaussian experiment into independent observation magnitudes and signs. Given the magnitudes, the joint law of the original spins and the observed signs is a zero-field ferromagnet obtained by attaching observation leaves. The original source-plus-vacuum current law, restricted back to the physical vertices, is unchanged. Its original Gram measure is unchanged as well when its observer indices remain the original physical indices.

There is also an all-time quantitative conversion: averaging the independent magnitudes in a **two-copy unnormalized sign numerator** produces a deterministic ferromagnetic bilayer whose interlayer coupling at physical site \(i\) is at most \(tq_i\). The exact normalizing factor of that numerator remains present. The actual normalized posterior replica law still has an inverse partition polynomial, and the original fourth-tensor pair kernel still has its third inverse power. Neither is identified with the unconditioned leaf-current law or the normalized bilayer.

Thus the results are finite identities and a scalar channel estimate. They do not pay the general original actual Gram mass, the moving deletion Hessian, or the desired uniform positive-time fourth-tensor upper bound. The original non-Gaussian conformal scaling-limit goal remains **OPEN**.

Let \(\Lambda\) be a finite loopless graph with finite pair couplings \(J_{ij}\ge0\), and let \(\mu_\Lambda\) be its zero-field Ising law. For every induced set \(U\), use
\[
 Z_U(h)=2^{-|U|}\sum_{\sigma_U}
 \exp\!\left(\sum_{\{i,j\}\subset U}J_{ij}\sigma_i\sigma_j+
                   \sum_{i\in U}h_i\sigma_i\right),\qquad Z_\varnothing=1,
\]
\[
 \zeta_U(h)=Z_U(h)/Z_U(0).
\]
Fields outside \(U\) are omitted, rather than assigned to spins that no longer exist. Keep the original full source and rates:
\[
 X=\sum_{x\in\Lambda}w_x\sigma_x,\quad w_x\ge0,\qquad
 G_{ij}=E_0\sigma_i\sigma_j,\quad F=Gw,\quad
 q_i\ge0,\quad q_iF_i\le w_i.
\tag{ALB1}
\]
Let \(I=\{i:q_i>0\}\), \(Q=\operatorname{diag}(q_i:i\in I)\),
\(s_i=\sqrt{q_i}\sigma_i\), and
\[
 A=\sqrt Q\,G\,\sqrt Q\big|_{I\times I},\qquad
 \rho=\|A\|_{\rm op}\le1.
\]
The finite channel identities below do not require this last operator bound. Section 7 records the bound it gives for the bilayer coupling scale. No source weight or rate is retuned.

At fixed \(t>0\), the actual observation and physical field are
\[
 O_i=t\sqrt{q_i}\sigma_i+\sqrt t\,Z_i,\qquad
 h_i=\sqrt{q_i}O_i=v_i\sigma_i+\sqrt{v_i}\,Z_i,\qquad v_i=tq_i,
\tag{ALB2}
\]
where the \(Z_i\) are independent standard normals, independent of the one original spin sample. This is the original simultaneous observation law.

## 2. Independent magnitudes and the actual sign law

For \(i\in I\), put \(a_i=|h_i|\) and \(\varepsilon_i=\operatorname{sign}(h_i)\). The event \(h_i=0\) has probability zero. The density of \(a_i\), for \(a>0\), is
\[
 g_v(a)=\frac{1}{\sqrt{2\pi v}}
 \left[\exp\!\left(-\frac{(a-v)^2}{2v}\right)
       +\exp\!\left(-\frac{(a+v)^2}{2v}\right)\right],\qquad v=v_i.
\tag{ALB3}
\]
Conditional on any complete original spin configuration, this is the same density: changing \(\sigma_i\) only exchanges the two Gaussian terms. Conditional independence of the noises therefore gives
\[
 \mathcal L(\sigma,a)=\mu_\Lambda(d\sigma)\,\gamma_t(da),
 \qquad \gamma_t(da)=\prod_{i\in I}g_{v_i}(a_i)\,da_i.
\tag{ALB4}
\]
In particular, the magnitudes are independent of the entire original spin configuration and are independent across observation coordinates. This is an assertion under the actual, unweighted experiment; it will not be silently transferred to a pair-tilted law.

The two possible signs, conditional on \(a_i\) and \(\sigma_i\), have probabilities
\[
 \Pr(\varepsilon_i=e\mid a_i,\sigma_i)
 =\frac{\exp(a_i e\sigma_i)}{2\cosh a_i},
 \qquad e\in\{-1,1\}.
\tag{ALB5}
\]
Indeed, the ratio of the Gaussian density at \(a_i e\) to its sum at \(\pm a_i\) is exactly ALB5. The signs are conditionally independent over \(i\), given \(a,\sigma\).

Consequently, given \(a\), the joint law of the physical spins and signs is
\[
 \mu_\Lambda(\sigma)\prod_{i\in I}
              \frac{\exp(a_i\varepsilon_i\sigma_i)}{2\cosh a_i}.
\tag{ALB6}
\]
It is the normalized zero-field ferromagnetic Ising law on the original graph with one new leaf \(\ell_i\), of spin \(\varepsilon_i\), joined to \(i\) by coupling \(a_i\). Summing the leaf spin contributes \(2\cosh a_i\), independent of the physical spin. Thus the physical marginal and the full source \(X\) remain precisely the original ones. The signs are the observation leaves; no source mass is placed on them, and no new observation rates are assigned to them in the original tensor.

Write \(\theta_i=\tanh a_i\), \(m=|I|\), and define the normalized channel polynomial
\[
 L_\theta(\varepsilon,\sigma)
   =\prod_{i\in I}(1+\theta_i\varepsilon_i\sigma_i),\qquad
 P_U(\varepsilon;\theta)
   =E_{\mu_U}\prod_{i\in I\cap U}
                        (1+\theta_i\varepsilon_i\sigma_i).
\tag{ALB7}
\]
Let \(P=P_\Lambda\). Each factor in the expectation is strictly positive for finite \(a\), so \(P_U>0\). Also
\[
 \zeta_U(a\varepsilon)
   =\left(\prod_{i\in I\cap U}\cosh a_i\right)P_U(\varepsilon;\theta).
\]
Summing ALB6 over the physical spins gives the **actual** conditional sign distribution
\[
 \Pr(\varepsilon\mid a)=2^{-m}P(\varepsilon;\theta)
 =\frac{\zeta_\Lambda(a\varepsilon)}
        {2^m\prod_{i\in I}\cosh a_i}.
\tag{ALB8}
\]
Its normalization is exact: \(2^{-m}\sum_\varepsilon P(\varepsilon;\theta)=1\). The signs are generally dependent under ALB8. In particular, for every set \(D\subset I\),
\[
 E\!\left[\prod_{i\in D}\varepsilon_i\,\middle|\,a\right]
 =E_0\!\left[\prod_{i\in D}\sigma_i\right]\prod_{i\in D}\theta_i.
\]
No uniform or independent sign distribution replaces ALB8.

If \(q_i=0\), then \(h_i=0\) and that coordinate carries no information. It may be omitted, as in \(I\), or represented by \(a_i=\theta_i=0\) and a new independent fair auxiliary sign. The latter sign is not claimed to be the sign of the deterministic number zero. The same convention treats \(t=0\): every amplitude is zero, every channel factor is one, and the posterior is the original prior.

## 3. The exact original pair kernel after the reduction

Keep the original complete union root-component law \(Q_k\) of RP and AC, with the marked physical root retained when the source and root coincide. In explicit terms,
\[
 Q_k(C)=\frac{\sum_x w_xW_{xk}(C)}{F_k}
             \left[\frac{Z_{\Lambda\setminus C}(0)}
                        {Z_\Lambda(0)}\right]^2,\qquad F_k>0,
\tag{ALB9}
\]
where \(W_{xk}(C)\) sums the original two currents on \(C\), of sources
\((\{x\}\triangle\{k\},\varnothing)\), whose full union is connected on all of \(C\) and contains the two marked endpoints. The individual current weight is
\(\prod_eJ_e^{n_e}/n_e!\). In the repeated-endpoint case the parity source is empty but the root remains; \(W_{kk}(\{k\})=1\).

For any fixed component \(C\), set
\[
 R_C(h)=\frac{\zeta_{\Lambda\setminus C}(h)}{\zeta_\Lambda(h)},\qquad
 P_C=P_{\Lambda\setminus C},\qquad
 b_C(\theta)=\prod_{i\in I\cap C}(1-\theta_i^2).
\]
Then ALB7 gives exactly
\[
 R_C(a\varepsilon)^2
       =b_C(\theta)\frac{P_C(\varepsilon;\theta)^2}
                         {P(\varepsilon;\theta)^2}.
\tag{ALB10}
\]
Thus, for \(S_{C,D}=R_C^2R_D^2\), any integrable scalar or matrix-valued function \(H\), and the same actual output in both factors,
\[
 \begin{split}
 E_{\rm actual}[S_{C,D}H(h)\mid a]
 &=\frac{b_Cb_D}{2^m}
       \sum_{\varepsilon\in\{-1,1\}^I}
       \frac{P_C^2P_D^2}{P^3}H(a\varepsilon)\\
 &=\frac{1}{2^m\prod_i\cosh a_i}
       \sum_\varepsilon
       \frac{\zeta_{\Lambda\setminus C}(a\varepsilon)^2
             \zeta_{\Lambda\setminus D}(a\varepsilon)^2}
            {\zeta_\Lambda(a\varepsilon)^3}H(a\varepsilon).
 \end{split}
\tag{ALB11}
\]
This retains the same third inverse power as the actual Gaussian density formula \(p_C^2p_D^2/p^3\). The numerator exterior partitions are also retained. ALB11 follows by multiplying ALB10 twice by ALB8; there is one sign draw and one actual output.

In particular, define both the conditional and total pair masses:
\[
 N_{C,D}(a)=\frac{b_Cb_D}{2^m}\sum_\varepsilon\frac{P_C^2P_D^2}{P^3}>0,
 \qquad
 \mathfrak Z_{C,D}(t)=\int\gamma_t(da)\,N_{C,D}(a)
                    =E_{\rm actual}R_C^2R_D^2.
\tag{ALB12}
\]
The conditional normalized sign law is
\[
 \nu_{C,D,a}(\varepsilon)
  =\frac{b_Cb_D P_C(\varepsilon)^2P_D(\varepsilon)^2}
        {2^mP(\varepsilon)^3N_{C,D}(a)}.
\]
Consequently
\[
 E_{\rm actual}[S_{C,D}H]
   =\int\gamma_t(da)\,N_{C,D}(a)\,
                         E_{\nu_{C,D,a}}H(a\varepsilon).
\tag{ALB13}
\]
Under the full normalized pair law \(\nu_{C,D,t}\), the amplitude marginal is
\[
 \frac{N_{C,D}(a)}{\mathfrak Z_{C,D}(t)}\,\gamma_t(da).
\tag{ALB14}
\]
It is generally neither the product measure \(\gamma_t\) nor independent of the pair. In particular, the scalar amplitude estimates below cannot be applied under \(\nu_{C,D,t}\) without restoring this density.

Here is the precise original Gram interface. Extend complement means and covariances by zero on \(C\), and put
\[
 B_C=\sqrt Q\,
    [G-\widetilde G_{\Lambda\setminus C}]\sqrt Q,\qquad
 \delta_C(h)=E_h\sigma-\widetilde E_{\Lambda\setminus C,h}\sigma,
\]
\[
 H_C(h)=\sqrt Q\,
 \left[\operatorname{Cov}_h(\sigma)
       -\widetilde{\operatorname{Cov}}_{\Lambda\setminus C,h}(\sigma)
       -2\delta_C(h)\delta_C(h)^{\mathsf T}\right]\sqrt Q.
\tag{ALB15}
\]
All these matrices are on the original physical observer set \(I\). The initial \(B_C\) is symmetric and entrywise nonnegative; it is not assumed positive semidefinite. Let \(f_k=\sqrt{q_k}F_k\) and
\[
 T_0=\sum_{k,i,j\in I}
       \kappa_{4,0}(X,s_k,s_i,s_j)^2,\qquad
 g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS}.
\]
The previously proved RP identities give
\[
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}
                  Q_k(C)Q_k(D)g_k(C,D),
\tag{ALB16}
\]
a probability on active roots and pairs. Here active means \(f_k>0\);
\(g_k(C,D)\ge q_k^2>0\) on such a root. Every ordered observer triple, including every repeated physical label, is included in \(T_0\). If there is no active root, the unnormalized tensor is zero and no \(\Pi_0\) or normalized ratio is formed.

ALB11 now gives the exact two interfaces
\[
 \mathcal L(t)
 =E_{\Pi_0}\mathfrak Z_{C,D}(t)
 =\int\gamma_t(da)\,E_{\Pi_0}N_{C,D}(a),
\tag{ALB17}
\]
\[
 \begin{split}
 \frac{E_{\rm actual}\|\kappa_{4,h}(X,s,s,s)\|_{\rm HS}^2}{T_0}
 =\int\gamma_t(da)\,E_{\Pi_0}\left[
 \frac{b_Cb_D}{2^m g_k(C,D)}
 \sum_\varepsilon\frac{P_C^2P_D^2}{P^3}
       \langle H_C(a\varepsilon),H_D(a\varepsilon)\rangle_{\rm HS}
                               \right].
 \end{split}
\tag{ALB18}
\]
Neither \(Q_k\) nor \(\Pi_0\) has been changed. The scalar contraction in ALB18 may have either sign, as in RP. No normalized sign law is substituted without its mass in ALB12.

All finite expectations appearing here exist. For example, the finite state-space sums give
\(\zeta_\Lambda(h)\ge \mu_\Lambda(\sigma)e^{h\cdot\sigma}\) for each spin state; ratios of two such finite positive exponential sums have at most exponential growth in \(\sum_i|h_i|\). Gaussian shifted densities have every such finite exponential moment. All means and covariances in ALB15 are bounded on a fixed graph.

## 4. Posterior replicas and unnormalized sign numerators are distinct

For fixed \(a\), the original posterior is
\[
 \mu(\sigma\mid\varepsilon,a)
     =\mu_\Lambda(\sigma)\frac{L_\theta(\varepsilon,\sigma)}
                                {P(\varepsilon;\theta)}.
\]
For any integer \(r\ge1\) and bounded observables \(A_1,\ldots,A_r\), the exact actual product formula is
\[
 \begin{split}
 E_{\rm actual}\!\left[\prod_{\alpha=1}^r
               E[A_\alpha(\sigma)\mid h]\,\middle|\,a\right]
 =2^{-m}\sum_\varepsilon P(\varepsilon;\theta)^{1-r}
       \prod_{\alpha=1}^r
              E_{\mu_\Lambda}
                    [A_\alpha(\sigma)L_\theta(\varepsilon,\sigma)].
 \end{split}
\tag{ALB19}
\]
The equality also describes the joint law of \(r\) conditionally independent posterior replicas and the shared observed signs. Summing the physical replicas gives
\(2^{-m}\sum_\varepsilon P^{1-r}P^r=1\), so its normalization has been checked directly. In exponential notation ALB19 is
\[
 \frac{1}{2^m\prod_i\cosh a_i}
       \sum_\varepsilon\zeta_\Lambda(a\varepsilon)^{1-r}
            \prod_{\alpha=1}^r
              E_{\mu_\Lambda}[A_\alpha(\sigma)e^{\sum_i a_i\varepsilon_i\sigma_i}].
\]
The factor \(\zeta_\Lambda^{1-r}\) is present for every \(r\), including \(r=4\).

For comparison, define the **unnormalized** common-sign numerator
\[
 \mathcal A_r(a;\sigma^1,\ldots,\sigma^r)
  =2^{-m}\sum_\varepsilon
          \prod_{\alpha=1}^rL_\theta(\varepsilon,\sigma^\alpha),
\]
\[
 Z_{{\rm ann},r}(a)
   =E_{\mu_\Lambda^{\otimes r}}\mathcal A_r
   =2^{-m}\sum_\varepsilon P(\varepsilon;\theta)^r.
\tag{ALB20}
\]
If normalized by \(Z_{{\rm ann},r}(a)\), this is a different joint replica law. Equivalently, before summing the common signs, its conditional sign distribution is proportional to \(P^r\), whereas the actual distribution is \(2^{-m}P\). It does not recover ALB19 by replacing \(P^{1-r}\) with the scalar \(Z_{{\rm ann},r}^{-1}\).

This distinction persists after amplitude averaging. Normalizing
\(\int\gamma_t(da)\mathcal A_r(a;\cdot)\) uses
\(\int\gamma_t(da)Z_{{\rm ann},r}(a)\), and is generally different both from the actual posterior law and from the \(\gamma_t\)-mixture of the separately normalized \(\mathcal A_r/Z_{{\rm ann},r}\). No one of these normalizers is omitted below.

## 5. The original current and Gram measure have an exact leaf lift

Fix a deterministic finite amplitude vector \(a\). Let
\(\widehat\Lambda_a\) denote the zero-field graph in ALB6. The normalized partition convention gives
\[
 Z_{\widehat\Lambda_a}(0)=Z_\Lambda(0)\prod_{i\in I}\cosh a_i.
\tag{ALB21}
\]
Consider two currents on this graph with physical source endpoints \(x,k\) and the usual source sets \((\{x\}\triangle\{k\},\varnothing)\). Neither current has a source at any leaf. Since a leaf has degree one, the multiplicity of its edge is even in each individual current. An even multiplicity contributes zero parity at its physical endpoint as well, so the physical edge configurations still satisfy exactly the original source constraints.

The current weight consequently factors into the original physical weight and independent leaf factors. In each individual current the leaf multiplicity \(n_i\) has law
\[
 \Pr(n_i=2j\mid a_i)
    =\frac{a_i^{2j}}{(2j)!\cosh a_i},\qquad j=0,1,\ldots .
\tag{ALB22}
\]
At \(a_i=0\), ALB22 means the point mass at \(n_i=0\). This law is independent of every physical current and of all other leaf edges. The two currents have independent leaf multiplicities. Their union occupies the leaf edge with probability
\[
 \Pr(n_i^1+n_i^2>0\mid a_i)
       =1-\cosh(a_i)^{-2}=\theta_i^2.
\tag{ALB23}
\]
The factors \(\cosh(a_i)^2\) cancel exactly in the normalized two-current law by ALB21. This is not an estimate that removes an uncontrolled exterior partition ratio.

The physical complete union root component therefore has the original law \(Q_k\). Conditional on that component \(C\), its extended component is
\[
 \widehat C=C\cup\{\ell_i:i\in I\cap C,\ \xi_i=1\},
 \qquad
 (\xi_i)_{i\in I}\ \hbox{independent Bernoulli variables of parameters }\theta_i^2.
\tag{ALB24}
\]
This statement includes the source/root repeated-endpoint channel. In that channel both currents have empty parity source, but the physical root is retained; adding an occupied pendant edge does not remove this mark. The nonnegative full-source mixture is also unchanged, because \(F_k\) and every physical source-endpoint correlation remain unchanged.

There is a corresponding Gram statement, with exactly specified observer indices. Delete \(\widehat C\) from \(\widehat\Lambda_a\) and examine only the remaining physical spins. Every remaining attached leaf can be summed, contributing a factor independent of its physical parent. A leaf whose parent was deleted is isolated and also sums to a spin-independent factor. Therefore the physical spin marginal on this complement is \(\mu_{\Lambda\setminus C}\). It follows that the deletion covariance on the original physical observers is precisely \(B_C\), independently of which leaves lie in \(\widehat C\).

Thus the full source, \(f_k\), the physical tensor \(T_0\), and
\(\langle B_C,B_D\rangle_{\rm HS}\) are unchanged by the leaf lift. The Gram measure constructed on the extended current components but using those **same physical source and observer indices** has physical marginal exactly \(\Pi_0\). Conditional on a physical pair \(C,D\) and the common \(a\), the two sets of leaf Bernoulli variables are independent, with parameters \(\theta_i^2\). For every nonnegative function \(\Phi\) of a root, its two physical components and their leaf sets, this is the exact identity
\[
 E_{\widehat\Pi_{0,a}}\Phi
   =E_{\Pi_0}\,E_{\xi^1,\xi^2\mid a}
       \Phi\!\left(k,C,D,\{\ell_i:i\in C,\xi_i^1=1\},
                         \{\ell_i:i\in D,\xi_i^2=1\}\right).
\tag{ALB25}
\]
In ALB25, \(\widehat\Pi_{0,a}\) denotes this explicit auxiliary leaf lift of the original Gram measure, not a posterior component law.

This proves a statement about **unconditioned zero-field currents** on the augmented graph. Conditioning the observed leaf spins to equal \(\varepsilon\) changes the posterior law and introduces the ratios in ALB10–ALB19. ALB24 or ALB25 is not an identity for the original \(Q_kR_C^2\) tilt, or for its original pair tilt \(S_{C,D}\).

## 6. All-time scalar amplitude bounds

Let \(S\) be a fair spin, \(Z\) a standard normal independent of it, and, for \(v\ge0\), set
\[
 H_v=vS+\sqrt v\,Z,\qquad
 p(v)=E\tanh^2 H_v,\qquad p_2(v)=E\tanh^4 H_v.
\tag{ALB26}
\]
The squared hyperbolic tangent is even, so \(p(v)\) and \(p_2(v)\) are also the corresponding expectations under \(|N(v,v)|\), the amplitude law in ALB3. In particular, the marginal values in any original graph are these same scalar functions; no independence of the original physical spins is assumed.

For clarity, an elementary Gaussian differentiation gives the complete time estimate. For \(v>0\), let \(E_+\) mean expectation under \(H=v+\sqrt v\,Z\), and write \(u=\tanh H\). Bayes' formula in the fair-spin channel gives
\[
 E[S\mid H]=\tanh H.
\]
Equivalently, for every bounded function \(\psi\) for which the expressions exist,
\[
 E_+[u\,\psi(u^2)]=E_+[u^2\psi(u^2)].
\tag{ALB27}
\]
Indeed, the unconditional density of \(H\) is even, and its conditional density given \(S=1\) is \(1+\tanh H\) times that even density. Expanding each side of ALB27 against this density cancels the odd terms and leaves the same even term.

For a smooth bounded function \(f\) with bounded first two derivatives, differentiating a shifted Gaussian and integrating by parts gives
\[
 \frac{d}{dv}E_+f(H)=E_+f'(H)+\frac12E_+f''(H).
\tag{ALB28}
\]
For example, differentiation of \(f(v+\sqrt v Z)\) gives
\(E[f'(H)(1+Z/(2\sqrt v))]\), and the Gaussian integration-by-parts identity converts its second term to \(\tfrac12E f''(H)\). All functions used below have bounded derivatives, so this is justified for every \(v>0\).

Take \(f(H)=\tanh^2H=u^2\). Its derivatives are
\(f'=2u(1-u^2)\) and \(f''=2(1-u^2)(1-3u^2)\). ALB27–ALB28 imply
\[
 \begin{split}
 p'(v)
 &=E_+[2u(1-u^2)+(1-u^2)(1-3u^2)]\\
 &=E_+[(1-u^2)^2]
  =E[(1-\tanh^2H_v)^2].
 \end{split}
\tag{ALB29}
\]
Bounded convergence gives \(p(0)=0\). Since
\((1-u^2)^2\le1-u^2\), integrate \(p'\le1-p\) from a positive \(\epsilon\), and then let \(\epsilon\downarrow0\). This proves, for every \(v\ge0\),
\[
 0\le p(v)\le1-e^{-v}\le\tanh v\le v.
\tag{ALB30}
\]
All inequalities in ALB30 are global in time. To check the middle one directly, put \(b=e^{-v}\in(0,1]\); then
\[
 \tanh v-(1-e^{-v})
       =\frac{b(1-b)^2}{1+b^2}\ge0.
\]
The last one follows by integrating the derivative bound
\((\tanh v)'=\operatorname{sech}^2v\le1\). In particular,
\[
 0\le\operatorname{arctanh}p(v)\le v
\quad\hbox{for every finite }v\ge0.
\tag{ALB31}
\]
At positive finite \(v\), \(0<p(v)<1\), so the inverse hyperbolic tangent is well defined.

A second all-time bound records the common-amplitude dependence of two lifted component copies. Applying ALB28 to \(f(H)=u^4\), and using ALB27 on the term \(u^3(1-u^2)\), gives
\[
 p_2'(v)=6E[u^2(1-u^2)^2]\le6p(v)\le6v.
\]
Together with \(p_2(0)=0\), the pointwise bound \(u^4\le u^2\), and Jensen's inequality, this yields
\[
 p(v)^2\le p_2(v)\le \min\{p(v),\,3v^2\}.
\tag{ALB32}
\]
These are differential inequalities integrated over the full interval from zero to \(v\), not assertions about convergence of a Taylor series. They use no small-time Taylor expansion.

## 7. What amplitude averaging does to the current lift and to two copies

First average ALB24 under the actual product amplitude law \(\gamma_t\). The physical current component stays independent of \(a\), because its conditional law is the same \(Q_k\) for every \(a\). The unmasked auxiliary leaf-edge occupancies then become independent Bernoulli variables of parameters
\[
 p_i=p(v_i)=E_{\gamma_t}\theta_i^2\le tq_i.
\tag{ALB33}
\]
For the pair lift ALB25, the amplitudes are **shared** by its two current copies. At each site, before restricting occupancies to \(i\in C\) and \(i\in D\), the two Bernoulli indicators have the joint distribution
\[
 \begin{array}{c|cc}
      &\xi_i^2=0&\xi_i^2=1\\ \hline
 \xi_i^1=0&1-2p_i+p_{2,i}&p_i-p_{2,i}\\
 \xi_i^1=1&p_i-p_{2,i}&p_{2,i}
 \end{array}
 \qquad p_{2,i}=p_2(v_i).
\tag{ALB34}
\]
The unmasked pairs \((\xi_i^1,\xi_i^2)\) are independent across sites and independent of the physical \((k,C,D)\). The included leaf sets are obtained by restricting these indicators to \(i\in C\) and \(i\in D\); their memberships are not asserted independent after averaging the physical components. The two unmasked indicators at one site are generally dependent:
\(p_{2,i}\ge p_i^2\), with strict inequality for \(v_i>0\).
The latter follows because \(\theta_i^2\) is then a nonconstant random variable. ALB32 also gives \(p_{2,i}\le3t^2q_i^2\). Replacing ALB34 with two independent Bernoulli variables of parameter \(p_i\) would lose the shared-amplitude dependence.

Now take the distinct object \(\mathcal A_2\) of ALB20. Summing one common sign at a site gives
\[
 \frac12\sum_{e=\pm1}
     (1+\theta_i e\sigma_i^1)(1+\theta_i e\sigma_i^2)
       =1+\theta_i^2\sigma_i^1\sigma_i^2.
\]
The independence in ALB4 therefore gives the exact unnormalized identity
\[
 \overline{\mathcal A}_2(\sigma^1,\sigma^2)
 :=\int\gamma_t(da)\,\mathcal A_2(a;\sigma^1,\sigma^2)
 =\prod_{i\in I}(1+p_i\sigma_i^1\sigma_i^2).
\tag{ALB35}
\]
Define \(j_i=\operatorname{arctanh}p_i\). Then
\[
 \overline{\mathcal A}_2
   =\left(\prod_i\operatorname{sech}j_i\right)
           \exp\!\left(\sum_i j_i\sigma_i^1\sigma_i^2\right),
 \qquad 0\le j_i\le tq_i.
\tag{ALB36}
\]
Thus normalizing \(\mu_\Lambda^{\otimes2}\overline{\mathcal A}_2\) produces exactly a deterministic zero-field ferromagnetic bilayer, with the original within-copy couplings and intercopy coupling \(j_i\) at site \(i\). Its normalizing factor is
\[
 \begin{split}
 \overline Z_{{\rm ann},2}
 &=E_{\mu_\Lambda^{\otimes2}}\overline{\mathcal A}_2\\
 &=\left(\prod_i\operatorname{sech}j_i\right)
       E_{\mu_\Lambda^{\otimes2}}
                    \exp\!\left(\sum_i j_i\sigma_i^1\sigma_i^2\right)\\
 &=\sum_{D\subset I}
      \left(E_0\prod_{i\in D}\sigma_i\right)^2\prod_{i\in D}p_i.
 \end{split}
\tag{ALB37}
\]
The empty subset contributes one, and all terms are nonnegative, so this factor is at least one. It is not generally equal to one. For two correlated physical spins with \(G_{12}=g>0\), both observed,
\(\overline Z_{{\rm ann},2}=1+g^2p(v_1)p(v_2)>1\) at positive time.
For any number \(N\) of independent identical such physical blocks, the same unnormalized factor is \((1+g^2p(v_1)p(v_2))^N\). This finite example shows why ALB37 is kept as an exact normalizer rather than silently bounded by a volume-independent constant. It is not an obstruction to the original actual tensor estimate.

Let \(P_*=\operatorname{diag}(p_i)\) and \(J_*=\operatorname{diag}(j_i)\) on \(I\). The original source and operator assumptions imply
\[
 p_iF_i\le tw_i,\qquad j_iF_i\le tw_i,
 \qquad
 \|\sqrt{P_*}G\sqrt{P_*}\|_{\rm op}\le t\rho,\qquad
 \|\sqrt{J_*}G\sqrt{J_*}\|_{\rm op}\le t\rho.
\tag{ALB38}
\]
Indeed, \(p_i,j_i\le tq_i\), so each matrix is entrywise bounded by \(tA\). They are symmetric covariance congruences and have nonnegative entries. Bounding signed test vectors by their absolute values proves the stated operator estimates. The \(F\) and \(G\) here are the original one-copy, zero-field quantities; they are not replaced by the coupled bilayer's covariance or source response.

ALB36–ALB38 identify a precise contact with MT: the deterministic couplings \(j_i\) generated here are no larger, site by site, than the bilayer couplings \(tq_i\) used there, and the original full source remains available in one physical copy. This is a comparison of coupling scales, not an assertion of fourth-tensor monotonicity between these models. No change from the original physical observer weights \(q_i\) to weights \(j_i/t\) is made. This note does not identify the normalized auxiliary model with ALB19, or invoke a multilayer tensor bound as a bound for ALB18.

There is also no implicit reduction of four common-sign copies to this bilayer. At one physical site, their amplitude-averaged unnormalized factor is
\[
 E_a\frac12\sum_{e=\pm1}
       \prod_{\alpha=1}^4(1+\theta e\sigma^\alpha)
 =1+p(v)\sum_{\alpha<\beta}\sigma^\alpha\sigma^\beta
                +p_2(v)\sigma^1\sigma^2\sigma^3\sigma^4.
\tag{ALB39}
\]
The last coefficient is \(p_2(v)\), not \(p(v)^2\). The original actual pair kernel has, in addition, its deleted-copy numerators and \(P^{-3}\) in ALB11. Removing the latter is not an application of ALB35.

## 8. Adoption boundaries and the remaining comparison

The finite claims established here are:

- The exact actual amplitude product law ALB3–ALB4, the conditional ferromagnetic leaf model ALB5–ALB8, and all zero-rate and zero-time conventions.
- The same-output pair identity ALB11, its two explicit normalizers ALB12–ALB14, and the original \(Q_k,\Pi_0\) interfaces ALB17–ALB18.
- The exact distinction between posterior products and unnormalized common-sign replica numerators in ALB19–ALB20.
- The unconditioned current and original physical Gram lift ALB21–ALB25, including the repeated physical source/root case.
- The global scalar bounds ALB29–ALB32, the correct shared-amplitude pair occupancies ALB34, and the unnormalized two-copy conversion with its retained partition factor ALB35–ALB38.
- The four-copy local identity ALB39, which specifies a further finite difference from two-copy gluing.

The smallest unpaid comparison in this route is between the unconditioned leaf-current lift and the **conditioned shared-sign** averages in ALB11 or ALB18, with their original \(P^{-3}\), exterior polynomials, and pair masses still present. The leaf probability bound is under \(\gamma_t\); under a fixed normalized pair law the amplitude density is instead ALB14. The bilayer coupling bound controls the explicitly defined unnormalized numerator after it is normalized by ALB37; it does not compare its normalizer, or that different law, with the actual posterior product.

Accordingly, this note supplies no general estimate \(\mathcal L(t)\le C_t\), no propagation of the original deletion covariance fee under \(\Pi_0\), and no estimate replacing \(H_C(h)\) by \(B_C\) in ALB18. It neither alters the previously established full fixed-\(R\) passage nor withdraws the previously paid original relative lower bound. None of those earlier results is being claimed as a new consequence of this bridge.

