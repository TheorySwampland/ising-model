# Native thermal stability and independence of bare energy

Date: 2026-10-06. The accepted native thermal continuity theorem gives an alternative proof and strengthened integrability, signed-heating, and local-regularity conclusions for energy independence in the strict critical power branch. The earlier [energy-independence theorem](../../../../../../../critical-3d-ising-conformal-limit/work/energy-independence.md), based on [current Hölder transfer](../../../../../../../critical-3d-ising-conformal-limit/work/current-holder-transfer.md), already proved independence and all fixed compact weakenings without CJN. Its hypotheses also cover an endpoint normalization and arbitrary common spin normalization beyond the setting here. It explicitly withheld convergence of energy second moments.

The later [thermal-tilt note](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/weak-thermal-tilt-independence.md) supplied a stronger compact integrability and signed-heating package, but its spin-stability argument was qualified because it used an unresolved CJN coupling-monotonicity input. The proof below obtains that package directly from the reviewed native estimate, then adds uniform energy exponential moments and all mixed energy/spin moments for Schwartz tests. It also extends the actual thermal tilt to spatially decaying, absolutely summable profiles and proves cell-field local regularity. It uses neither the unresolved monotonicity nor a defect estimate in a tilted state. Independence itself is an inherited conclusion, not claimed here for the first time. The complete proof, including the non-Gaussian joint-deformation corollary, passes the [fresh independent review](../../../../../../../critical-3d-ising-conformal-limit-2/msg/native-energy-independence-review.md).

## Hypothesis and statement

Let \(P_c\) be the actual infinite-volume free, zero-field, nearest-neighbor critical Ising state on \(\mathbb Z^3\), and write \(G_c(x-y)=E_c[\sigma_x\sigma_y]\). Assume
\[
 c(1+|z|)^{-p}\le G_c(z)\le C(1+|z|)^{-p},
 \qquad 1<p<\frac32,
 \qquad \chi_N=N^{3-p}.
 \tag{1}
\]
The lower bound can be replaced throughout the stability and independence argument by the positive-source variance lower bounds used in the native thermal theorem. Both bounds in (1) are hypotheses, not results about the three-dimensional critical exponent.

Define the spin field by
\[
 \Phi_N(f)=\frac1{\sqrt{N^3\chi_N}}
                \sum_{x\in\mathbb Z^3}f(x/N)\sigma_x,
 \qquad f\in\mathcal S(\mathbb R^3).
 \tag{2}
\]
Consider a sequence \(N\to\infty\) along which \(\Phi_N\) converges in law in \(\mathcal S'\) to a centered Gaussian field \(\Phi\). The critical envelope and ordinary Ising pairing domination give uniform moments of every fixed smeared field, so this convergence also gives all fixed mixed spin moments. In particular, for every nonzero nonnegative \(f\in C_c^\infty\), the original critical normalized fourth defect \(\delta_N(f)\) from the native theorem tends to zero. There is no assumption about a fourth defect after changing the couplings.

For a deterministic bond profile \(b_N=(b_{N,e})\), set
\[
 Z_N(b_N)=\frac1{\chi_N}\sum_{e=uv}b_{N,e}
                   [\sigma_u\sigma_v-G_c(u-v)].
 \tag{3}
\]
The initial argument uses profiles with one fixed bound \(\sup_{N,e}|b_{N,e}|\le B<\infty\), supported on edges whose endpoints lie in one fixed macroscopic box \(\Lambda_{LN}\). The weighted extension below allows the more general bound \(|b_{N,\{x,x+e_\nu\}}|\le B(1+|x|/N)^{-m}\) for some fixed \(m>3\), including every fixed Schwartz profile. Profiles may depend on \(N\), need not be smooth, and may have either sign. They are actual nearest-neighbor bond observables with fixed normalization \(\chi_N\); the decaying-profile series is absolutely convergent at each fixed \(N\).

The following conclusions hold along the Gaussian sequence.

* For every finite family of the compact or decaying profiles, the energy vector is tight and has a uniform exponential moment on a two-sided neighborhood of zero. Every joint subsequential limit of that vector and \(\Phi_N\) has independent energy and spin coordinates. All fixed mixed polynomial moments of the energy vector and smeared spin variables converge along that joint subsequence.
* The three cell energy fields defined below are tight in \((\mathcal S')^3\), and locally in \(H^{-s}\) for every \(s>p\). Every joint field subsequential limit has independent energy and spin sigma-fields, with convergence of all fixed mixed Schwartz energy and spin moments. The exponential-moment assertion for Schwartz energy tests uses the additional weighted matrix argument below; covariance tightness alone would not give it.
* For any fixed signed compact or decaying profile sequence \(b_N\), there is \(\eta>0\), depending only on its common profile bounds, \(p\), and the envelope constants, such that the actual Ising laws at \(K_e=\beta_c+\lambda b_{N,e}/\chi_N\) have the same spin-field limit and all fixed smeared spin moments whenever \(|\lambda|<\eta\). For \(b_N\ge0\), the conclusion for weakening \(K_e=\beta_c-tb_{N,e}/\chi_N\) holds for every fixed \(t\ge0\). No uniform-temperature change of the whole lattice is asserted.

## Energy exponential moment

This part needs the upper bound in (1), but no Gaussian hypothesis. It gives a direct differential proof of the exponential control whose valid determinant-based predecessor appeared in the [thermal-tilt note, Section 3](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/weak-thermal-tilt-independence.md#3-two-sided-exponential-energy-control). Neither proof needs the disputed CJN input.

First work in a finite free box \(H\) containing the selected bonds. Let \(0\le a_e\le1\), let \(D\) contain their endpoints, and write
\[
 E_a=\sum_{e=uv}a_e\sigma_u\sigma_v,
 \qquad K_e(t)=\beta_c+t a_e,
 \qquad C_t=(\langle\sigma_i\sigma_j\rangle_t)_{i,j\in D}.
 \tag{4}
\]
Let \(A\) be the symmetric weighted adjacency matrix on \(D\), with \(A_{uv}=a_{uv}\) on selected bonds. Thus \(\|A\|_{\rm op}\le6\). The matrix \(C_t\) is positive semidefinite and has nonnegative entries. GKS and the four-spin Lebowitz inequality give
\[
 0\le C_t'\le C_t A C_t
 \quad\hbox{entrywise}.
 \tag{5}
\]
Indeed, the \(i,j\) entry is a sum of \(a_{uv}\operatorname{Cov}_t(\sigma_i\sigma_j,\sigma_u\sigma_v)\), whose upper bound is the sum of \(a_{uv}(C_{iu}C_{jv}+C_{iv}C_{ju})\). Repeated sites obey the same inequality. Equation (5) is not a Loewner-order assertion.

Put \(u(t)=\|C_t\|_{\rm op}\) and \(q(t)=\|C_t\|_{\rm HS}\). Both matrices on the right side of the entrywise comparison have nonnegative entries. Perron--Frobenius monotonicity bounds their operator norms, and entrywise monotonicity bounds their Hilbert--Schmidt norms. Consequently, almost everywhere on a ferromagnetic heating interval,
\[
 u'(t)\le6u(t)^2,
 \qquad q'(t)\le6u(t)q(t).
 \tag{6}
\]
The norm-derivative inequalities follow from the corresponding bounds on \(\|C_t'\|\); differentiability of a largest eigenvector is not required.

The critical envelope dominates every initial finite free correlation. Uniformly in \(H\), for \(D\subseteq\Lambda_{LN}\),
\[
 \begin{aligned}
 u(0)&\le\max_{i\in D}\sum_{j\in D}G_c(i-j)
                    \le c_u\chi_N,\\
 q(0)^2&\le |D|\sum_{|z|\le C_LN}G_c(z)^2
                    \le c_q^2\chi_N^2.
 \end{aligned}
 \tag{7}
\]
The second estimate uses \(2p<3\): its scale is \(N^3N^{3-2p}=\chi_N^2\). Solving (6), for \(0\le t\le(12c_u\chi_N)^{-1}\), gives
\[
 u(t)\le2c_u\chi_N,
 \qquad q(t)\le2c_q\chi_N.
 \tag{8}
\]
For weakening, \(C_t\le C_0\) entrywise as long as the couplings stay nonnegative, and hence \(q(t)\le q(0)\).

The same four-spin inequality implies
\[
 \operatorname{Var}_t(E_a)
 \le\frac12\operatorname{Tr}(A C_t A C_t)
 \le\frac12\|A\|_{\rm op}^2\|C_t\|_{\rm HS}^2
 \le18q(t)^2.
 \tag{9}
\]
For the middle inequality, \(\operatorname{Tr}(ACAC)=\langle AC,CA\rangle_{\rm HS}\le\|AC\|_{\rm HS}\|CA\|_{\rm HS}\). The trace is nonnegative because it also equals \(\|C^{1/2}AC^{1/2}\|_{\rm HS}^2\); no positivity of \(A\) as a quadratic form is assumed.

Center \(E_a\) first at its mean in this finite original box. For
\[
 \ell_H(\lambda)=
 \log\left\langle\exp\left\{
       \frac{\lambda}{\chi_N}(E_a-\langle E_a\rangle_{H,0})
                         \right\}\right\rangle_{H,0},
\]
one has \(\ell_H(0)=\ell_H'(0)=0\) and
\[
 \ell_H''(\lambda)=\chi_N^{-2}
                    \operatorname{Var}_{\lambda/\chi_N}(E_a).
\]
Equations (7)--(9), followed by double integration, yield constants \(\eta_0,C_0>0\), independent of \(N,H,a\), such that, for all sufficiently large \(N\),
\[
 \boxed{\quad
 \left\langle e^{\lambda(E_a-\langle E_a\rangle_{H,0})/\chi_N}
        \right\rangle_{H,0}\le e^{C_0\lambda^2}
       \quad (|\lambda|\le\eta_0).
 \quad}
 \tag{10}
\]
For cooling the stronger bound holds on its full ferromagnetic interval:
\[
 \boxed{\quad
 1\le\left\langle e^{-t(E_a-\langle E_a\rangle_{H,0})/\chi_N}
          \right\rangle_{H,0}
       \le e^{9c_q^2t^2},
 \qquad 0\le t\le\beta_c\chi_N.
 \quad}
 \tag{11}
\]
Jensen supplies the lower bound. Constants change harmlessly for profiles bounded by \(B\).

At each fixed \(N\), \(E_a\) is a bounded function of finitely many spins. Taking the free exhaustion sends its original box mean to \(E_cE_a\), and sends the finite Gibbs tilt exactly to
\[
 \frac{e^{\lambda Z_N(a)}}{E_c e^{\lambda Z_N(a)}}\,dP_c.
 \tag{12}
\]
Thus (10)--(11) hold in the actual infinite critical state, with critical centering. The law (12) is exactly the infinite free-exhaustion state with the indicated local coupling changes. No uniform-in-\(N\) bound on the fixed-\(N\) microscopic density is needed for this passage, and no globally supercritical comparison is made. The limit order is outer free volume first, then \(N\to\infty\).

For signed profiles write \(b=b^+-b^-\). Hölder applied to (10) gives a common two-sided exponential neighborhood for \(Z_N(b)\). Applying this to finitely many positive and negative parts, and using \(e^{\eta\sum_j|z_j|}\le\sum_{\epsilon\in\{-1,1\}^r}e^{\eta\sum_j\epsilon_jz_j}\), gives
\[
 \sup_N E_c\exp\!\left(\eta\sum_{j=1}^r|Z_N(b_N^j)|\right)<\infty
 \tag{13}
\]
for some \(\eta>0\). This proves tightness and uniform integrability of every fixed polynomial in the compact energy vector.

## Native stability gives a factorized mixed transform

Fix a nonnegative compact profile \(a_N\), bounded by one. The law with density \(e^{-tZ_N(a_N)}/E_c e^{-tZ_N(a_N)}\) changes the actual couplings to \(\beta_c-ta_{N,e}/\chi_N\). For each fixed \(t\ge0\), its fractional high-temperature attenuation obeys
\[
 \max_e\left(1-
       \frac{\tanh(\beta_c-ta_{N,e}/\chi_N)}{\tanh\beta_c}
          \right)\le C\frac{t}{\chi_N}.
 \tag{14}
\]
For a finite real family of compact spin tests, take a fixed nonnegative smooth envelope \(f\) dominating them. The accepted native estimate and FK transport therefore give a coupling for their vectors \(X_N,X_N^{(-t,a)}\) such that
\[
 E|X_N-X_N^{(-t,a)}|^2
       \le C_{f,L,t}\delta_N(f)^{1/4}\longrightarrow0.
 \tag{15}
\]
This step uses only the original critical defect. In particular it does not need raw-defect monotonicity, a sparse-dilution inequality with the disputed input, or a signed-source convex-order assertion.

Consider nonnegative profiles \(a_N^1,\ldots,a_N^r\), and a vector \(t_j>0\) in a sufficiently small fixed neighborhood of zero. Their simultaneous negative energy tilt is one compact weakening profile, so (15) applies. For every real spin Fourier parameter \(u\), the exact Gibbs identity reads
\[
 \frac{E_c[e^{-\sum_jt_jZ_N(a_N^j)}e^{iu\cdot X_N}]}
      {E_c e^{-\sum_jt_jZ_N(a_N^j)}}
       =E_{N,-t}e^{iu\cdot X_N}.
 \tag{16}
\]
The right side has the same limit as \(E_c e^{iu\cdot X_N}\), by (15). Along any joint weakly convergent subsequence \((X_N,Z_N)\Rightarrow(X,Z)\), (13) supplies uniform integrability of the exponentials on a smaller neighborhood. Passing to the limit gives
\[
 E[e^{-t\cdot Z}e^{iu\cdot X}]
     =E e^{-t\cdot Z}\,E e^{iu\cdot X}
 \qquad(t_j>0,\ |t|\hbox{ sufficiently small}).
 \tag{17}
\]

Here is the uniqueness step, to distinguish independence from zero mixed covariance. For fixed \(u\), form the finite complex measure
\[
 \mu_u(dz)=
 \bigl(E[e^{iu\cdot X}\mid Z=z]-E e^{iu\cdot X}\bigr)P_Z(dz).
\]
It has a two-sided exponential neighborhood by (13). Its Laplace transform vanishes on the real open cone in (17). Choose an interior point of that cone and multiply the measure by its positive exponential tilt. The tilted transform is analytic on a tube containing a real neighborhood of zero, where it vanishes. Iterated one-variable analytic uniqueness makes its Fourier transform zero, and Fourier uniqueness makes the tilted measure, hence \(\mu_u\), zero. Thus \(Z\) and \(X\) are independent. This uses only local analyticity in the energy parameter.

For signed energy profiles, first apply the argument jointly to every positive and negative part, then take their differences. Signed spin tests were already included in (15); their characteristic functions require no analytic continuation from a positive-source cone. A countable determining family of compact spin tests determines the full \(\mathcal S'\) spin sigma-field, so every compact energy limit vector is independent of the full limiting spin field.

For completeness, the spin-source transforms cause no hidden moment issue. Ordinary labelled Ising Wick domination and the power envelope imply, for any fixed finite real test family and its linear combination \(X_N(u)\),
\[
 E_c|X_N(u)|^{2k}\le (2k-1)!!\,C_u^k,
 \qquad E_c e^{sX_N(u)}\le e^{C_us^2/2}.
 \tag{18}
\]
The bound follows by taking absolute coefficients before the positive-source pairing estimate; it holds for compact and Schwartz tests. These estimates give entire spin moment-generating transforms on every fixed finite source space. The independence proof itself uses the bounded characteristic tests in (16). Hölder with (13) and (18) gives uniform integrability of every fixed mixed energy/spin polynomial, proving the stated mixed-moment convergence and factorization.

## Cell energy field and Schwartz scope

For the three positive coordinate directions \(\nu\), let \(Q_{N,x}=x/N+[0,1/N)^3\) and define
\[
 \mathcal E_{N,\nu}(y)=\frac{N^3}{\chi_N}
       [\sigma_x\sigma_{x+e_\nu}-G_c(e_\nu)]
       \quad(y\in Q_{N,x}).
 \tag{19}
\]
Then \(\mathcal E_{N,\nu}(g)=Z_N(b_{N,g,\nu})\), where \(b_{N,(x,x+e_\nu)}=N^3\int_{Q_{N,x}}g\). For compact \(g\), these are precisely the bounded compact profiles above. Each field is a bounded function at fixed \(N\), and hence defines a tempered distribution. The cell convention is important: an atomic energy measure need not belong to \(H^{-s}\) at fixed \(N\) when \(s\le3/2\).

GKS compares a shifted two-point function to an unshifted one by one inverse nearest-neighbor correlation. Together with Lebowitz, it gives, for all directions,
\[
 0\le\operatorname{Cov}_c(\sigma_x\sigma_{x+e_\nu},
                         \sigma_y\sigma_{y+e_\mu})
                 \le C G_c(x-y)^2.
 \tag{20}
\]
For example \(G_c(x-y)\ge G_c(e_\nu)G_c(x+e_\nu-y)\), and two such shifts handle the four-spin upper bound. The nearest-neighbor correlation is bounded below by \(\tanh\beta_c>0\). Scaling (20) and using the cell geometry yields the uniform kernel bound
\[
 |E_c[\mathcal E_{N,\nu}(u)\mathcal E_{N,\mu}(v)]|
                 \le C|u-v|^{-2p},\qquad u\ne v.
 \tag{21}
\]
Consequently
\[
 E_c|\mathcal E_{N,\nu}(g)|^2
 \le C\iint |g(u)g(v)|\,|u-v|^{-2p}\,du\,dv
 \le C\left[\sup_u(1+|u|)^4|g(u)|\right]^2.
 \tag{22}
\]
For the last step, split \(|u-v|<1\) and its complement, using \(2p<3\), \(\|g\|_\infty\), and \(\|g\|_1\). This continuous Schwartz seminorm gives characteristic-functional equicontinuity at zero. The standard tempered-distribution tightness criterion, in the form of [Biermé--Durieu--Wang, Lemma 5.2](https://arxiv.org/html/1706.09326v1), gives tightness for the strong \(\mathcal S'\) topology. The same bound shows that compact cutoffs of any fixed Schwartz test approximate it uniformly in \(L^2(P_c)\).

There is also a sharper local regularity statement. With a compact smooth cutoff, use a torus containing its support only as a norm convention. For \(p<s'<3/2\), the Bessel kernel of order (2s') is bounded near the diagonal by \(C|u-v|^{2s'-3}\). Equation (21) bounds the expected squared \(H^{-s'}\) norm by a constant times
\[
 \int_0^1 r^{2s'-2p-1}\,dr<\infty.
 \tag{23}
\]
For a desired \(s>p\), choose \(p<s'<\min(s,3/2)\) and use the compact embedding \(H^{-s'}\hookrightarrow H^{-s}\). This proves tightness in \(H^{-s}_{\rm loc}\), including all three directions jointly. No periodic Ising boundary condition is introduced.

Every joint subsequential limit of these energy fields and \(\Phi_N\) has independent sigma-fields: apply the preceding independence theorem to finite compact energy and spin test families, and then use countable determining families. Alternatively, Schwartz energy tests follow by the uniform \(L^2\) cutoff approximation from (22). This already establishes distributional independence for the full tempered energy fields. Obtaining exponential integrability and all energy moments for Schwartz tests requires the separate estimate in the next section.

## Weighted energy exponential moment

Assume, writing each nearest-neighbor edge in one positive coordinate direction,
\[
 |b_{N,\{x,x+e_\nu\}}|\le B\rho_{m,N}(x),
 \qquad
 \rho_{m,N}(x)=(1+|x|/N)^{-m},
 \qquad m>3.
 \tag{24}
\]
Compact profiles satisfy such a bound with a constant depending on their support. Cell averages of a fixed Schwartz test do too. Begin with \(b_N\ge0\), a finite edge cutoff, and a finite outer free graph. Let \(\Gamma\) be its correlation matrix restricted to the cutoff endpoints, and put
\[
 J_{uv}=\frac{b_{N,\{u,v\}}}{2\chi_N},\qquad
 d_i=\sum_jJ_{ij},\qquad D=\operatorname{diag}(d_i),\qquad
 T=\Gamma^{1/2}J\Gamma^{1/2},\qquad
 S=\Gamma^{1/2}D\Gamma^{1/2}.
 \tag{25}
\]
All matrices in this argument are finite. In particular, no square root of an unbounded infinite critical convolution operator is used.

The elementary bond quadratic form gives \(-D\preceq J\preceq D\), and hence \(-S\preceq T\preceq S\). These are genuine Loewner comparisons of the auxiliary matrices, distinct from the entrywise derivative comparison (5). The adjacency shift in (24) gives \(d_i\le CB\chi_N^{-1}\rho_{m,N}(i)\).

For any \(0<\alpha<3\),
\[
 \sup_i\sum_j(1+|i-j|)^{-\alpha}\rho_{m,N}(j)
       \le C_mN^{3-\alpha},
 \qquad \sum_j\rho_{m,N}(j)\le C_mN^3.
\]
Split the first sum at \(|i-j|=N\): inside, use \(\rho\le1\) and the shell sum; outside, use the bound \(N^{-\alpha}\) and the second estimate. Weighted Schur, applied to \(D^{1/2}\Gamma D^{1/2}\) with weight \(\sqrt{d_i}\) on the nonzero coordinates, therefore gives
\[
 \begin{aligned}
 \|T\|_{\rm op}
 &\le\|S\|_{\rm op}
 =\|D^{1/2}\Gamma D^{1/2}\|_{\rm op}
 \le\sup_i\sum_jG_c(i-j)d_j\le C B,\\
 \|T\|_{\rm HS}^2
 &\le\|S\|_{\rm HS}^2
 =\sum_{i,j}d_id_j\Gamma_{ij}^2
 \le \frac{CB^2}{\chi_N^2}N^3N^{3-2p}
 \le C B^2.
 \end{aligned}
 \tag{26}
\]
For the Hilbert--Schmidt comparison, \(-S\preceq T\preceq S\) implies \(T=S^{1/2}KS^{1/2}\) with a self-adjoint contraction \(K\) on the support of \(S\). Schatten Hölder gives \(\|T\|_{\rm HS}\le\|S^{1/2}\|_4^2=\|S\|_{\rm HS}\). The weighted convolutions above use \(\alpha=p\) and \(\alpha=2p\), both strictly below three. All estimates are uniform in both cutoffs.

Now let \(Q=\sigma^{\mathsf T}J\sigma\) and center it at its original finite expectation, \(\langle Q\rangle=\operatorname{Tr}T\). The ordinary labelled Ising pairing inequality, including repeated labels, bounds every raw moment of \(Q\) by that of \(Y^{\mathsf T}JY\), where \(Y\) is a centered Gaussian vector with covariance \(\Gamma\): all coefficients in the expansion of \(Q^k\) are nonnegative. Summing the positive-parameter exponential series and using Gaussian quadratic integration yields
\[
 \begin{aligned}
 \langle e^{\lambda(Q-\langle Q\rangle)}\rangle
 &\le e^{-\lambda\operatorname{Tr}T}
              \det(I-2\lambda T)^{-1/2}\\
 &\le \exp\!\left[
   \frac{\lambda^2\|T\|_{\rm HS}^2}
        {1-2\lambda\|T\|_{\rm op}}\right],
 \qquad 0\le2\lambda\|T\|_{\rm op}<1.
 \end{aligned}
 \tag{27}
\]
The linear trace cancels exactly; \(J\) and \(T\) need not be positive semidefinite. Absolute Gaussian exponential integrability on the displayed interval justifies the series. This is the valid determinant argument of the inherited thermal-tilt note, now with the cutoff-uniform weighted estimate (26).

For the negative sign, differentiation along actual weakening gives \(\ell''(t)=\operatorname{Var}_t(Q)\le2\operatorname{Tr}(\Gamma_tJ\Gamma_tJ)\le2\|T\|_{\rm HS}^2\), using the nonnegative entries of \(J\) and GKS. Thus the centered negative exponential is bounded by \(\exp(CB^2t^2)\) on the ferromagnetic interval, which contains every fixed \(t\ge0\) eventually. This repeats the valid reasoning behind (11), with the weighted matrix bound replacing a compact box estimate. Splitting signed profiles into positive and negative parts and applying Hölder now gives a common two-sided exponential neighborhood under (24).

First take the outer free volume to infinity at fixed \(N\) and finite cutoff, retaining the correct critical centering as before. Then remove the spatial cutoff. For each fixed \(N\), \(\sum_e|b_{N,e}|<\infty\), so the centered energy series converges uniformly in the spin configuration. Its exponentials converge as well. The uniform estimates (26)--(27) therefore pass to the actual infinite-state random variable \(Z_N(b_N)\). This limiting argument uses finite determinants only.

There is also a uniform tail estimate. Choose \(3<m_0<m\), and let \(b_N^{(R)}\) retain only bonds whose anchor lies in \(\Lambda_{RN}\). Then \(b_N-b_N^{(R)}\) is bounded by \(C\varepsilon_R\rho_{m_0,N}\), with \(\varepsilon_R=B(1+R)^{-(m-m_0)}\). Apply the two-sided exponential estimate to the tail divided by \(\varepsilon_R\). For every fixed \(k<\infty\),
\[
 \sup_N\|Z_N(b_N)-Z_N(b_N^{(R)})\|_{L^k(P_c)}
          \le C_k\varepsilon_R\longrightarrow0.
 \tag{28}
\]
The constants are uniform in \(N,R\); an empty tail causes no issue. For every finite family satisfying common bounds of the form (24), the same argument gives
\[
 \sup_N E_c\exp\!\left(\eta\sum_j|Z_N(b_N^j)|\right)<\infty
 \tag{29}
\]
for some \(\eta>0\). In particular all Schwartz energy evaluations have such a finite-family exponential neighborhood.

Equation (28), followed by the compact independence theorem at each fixed \(R\), proves independence of any jointly limiting decaying-profile energy vector from the spin field. It also supplies the cutoff passage for every fixed mixed moment, by Hölder and (18), (29). For fixed Schwartz energy tests this proves all mixed energy/spin moment convergence in the joint field statement, including second energy moments; it is stronger than the covariance-only conclusion following (22).

Finally, the decaying-profile tilt is an actual free-state perturbation. At each fixed \(N\), the absolutely summable coupling changes \(\lambda b_{N,e}/\chi_N\) have a uniformly convergent total spin interaction. Approximating that interaction by a finite set, uniformly in the enclosing free box, identifies the free exhaustion with the density \(e^{\lambda Z_N(b_N)}/E_ce^{\lambda Z_N(b_N)}\). Small signed parameters are eventually ferromagnetic, as are all fixed weakenings. The spatially constant thermal perturbation is outside (24).

## Actual signed thermal tilt

Let \(b_N\) be a fixed signed compact profile sequence or a decaying sequence satisfying (24), and let \(|\lambda|<\eta\). Choose \(\eta\) small enough that (13) or (29) supplies a uniform \(L^q\) bound, \(q>1\), for
\[
 D_N=\frac{e^{\lambda Z_N(b_N)}}{E_c e^{\lambda Z_N(b_N)}}.
 \tag{30}
\]
The denominator is at least one by Jensen, since critical centering is retained. The law \(D_NdP_c\) is exactly the actual inhomogeneously perturbed Gibbs law with \(K_e=\beta_c+\lambda b_{N,e}/\chi_N\), eventually ferromagnetic. Along any joint energy/spin subsequence, exponential uniform integrability and independence make the limiting reweighting act only on energy. Its spin marginal is therefore the original Gaussian law.

This argument also gives full-field tightness: for any event \(A\), \(P_{D_N}(A)\le\|D_N\|_q P_c(A)^{1-1/q}\), so critical \(\mathcal S'\) compact sets transfer to the tilted laws. It does not assume a new pointwise power bound under heating. Hölder and the critical bounds (18) give uniform integrability of every fixed smeared spin polynomial. Since every subsequence has the same resulting spin marginal, the whole tilted sequence converges to \(\Phi\), with its fixed smeared moments.

For a nonnegative profile and every fixed \(t\ge0\), (11), or its weighted counterpart following (27), supplies the needed \(L^q\) density bound at \(-qt\) for all sufficiently large \(N\). Independence then proves the same conclusion for the density \(e^{-tZ_N}/E_ce^{-tZ_N}\). The native theorem already supplies the compact fixed-weakening conclusion directly; the present argument extends it to the decaying class (24). No claim for arbitrary positive heating strengths or growing heating strengths follows. The separately proved slowly growing weakening window remains the compact-profile window in native thermal stability; extending that window to noncompact profiles would require further uniform control of the strength times the stochastic tail.

## Consequence for the Wick square

The predecessor's [microscopic energy comparison](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/microscopic-energy-and-wick-square.md) distinguished bare bond energy from a mesoscopically constructed Wick square. Its source-response route inherited the unresolved input. The older CJN-free independence theorem already excludes a nonconstant energy limit measurable in the spin field; the uniform energy-square integrability proved here additionally justifies the limiting quadratic identity below.

To justify a covariance kernel for the Gaussian branch, first replace the atomic spin field by the cell interpolation \(N^{p/2}\sigma_x\) on \(Q_{N,x}\). Fixed compact smooth-test differences tend to zero in \(L^2\), by their \(O(N^{-1})\) coefficient error and the covariance envelope. The interpolated covariance is \(h_N(u,v)=N^pG_c(x-y)\le C|u-v|^{-p}\). Since \(2p<3\), these kernels are bounded in \(L^2\) on each compact product, and every weak \(L^2\) limit is identified by the limiting smeared covariances as the Gaussian covariance kernel \(C(u,v)\). This also excludes a contact term. Thus \(C\) is locally square integrable.

The Wick square \(W(g)=:\!\Phi^2\!:(g)\) is consequently well-defined for compact smooth \(g\), by mollification in \(L^2\), and is measurable with respect to the spin field. If \(Z(g)\) is any limiting centered bare-energy statistic covered above, independence and the compact moment bounds imply
\[
 E[Z(g)W(h)]=0,
 \qquad
 E|Z(g)-W(h)|^2
       =E|Z(g)|^2+E|W(h)|^2.
 \tag{31}
\]
Whenever the Wick-square variance is positive, a limiting bare-energy statistic cannot equal that Wick square. More generally, the limiting energy sigma-field contains no nonconstant variable measurable with respect to the spin field. In Gaussian covariance notation,
\[
 \operatorname{Cov}(\Phi(f)^2,Z(g))=0,
 \qquad
 \operatorname{Cov}(\Phi(f)^2,W(h))
             =2\int h(x)(Cf)(x)^2\,dx.
 \tag{32}
\]
The latter is positive for nonnegative tests with nonzero form factor, as in the two-sided power setting. Bounded multiplicative renormalizations of the bare compact energy do not change this obstruction: pass to a convergent scalar subsequence and apply independence. A diverging renormalization is not excluded.

## Thermal deformation without a Gaussian premise

The energy exponential estimate also controls thermal deformation on a possibly non-Gaussian branch. Retain only the upper power bound in (1), the normalization (2), and the cell energy fields (19). The common spin covariance envelope and (22) give joint tightness. Suppose that along a joint subsequence their law converges to \(\nu\), a law of \((\Psi,\mathcal E_1,\mathcal E_2,\mathcal E_3)\), with no Gaussian or independence assumption. Fix a directional Schwartz profile \(\mathbf h=(h_1,h_2,h_3)\), set \(\mathcal E(\mathbf h)=\sum_\nu\mathcal E_\nu(h_\nu)\), and use its cell-average bond coefficients \(b_N\). For sufficiently small signed \(\lambda\), or for every fixed \(\lambda=-t\le0\) if all \(h_\nu\ge0\), the actual free state at \(K_e=\beta_c+\lambda b_{N,e}/\chi_N\) satisfies
\[
 \mathcal L_{K_N}\bigl(\Phi_N,\mathcal E_{N,1},
                            \mathcal E_{N,2},\mathcal E_{N,3}\bigr)
 \ \Longrightarrow\
 d\nu_\lambda=
 \frac{e^{\lambda\mathcal E(\mathbf h)}}
      {\int e^{\lambda\mathcal E(\mathbf h)}\,d\nu}\,d\nu,
 \tag{33}
\]
with all fixed mixed Schwartz spin and energy moments. The observables on the left retain their original critical energy centering. To prove (33), use the exact summable-interaction Gibbs density, joint weak convergence, and exponential uniform integrability at a strictly larger parameter supplied by (29), or by the all-strength negative bound. These pass the numerator and denominator of every bounded continuous joint test. Hölder, the higher energy moments, and the spin bounds (18) supply uniform integrability for each polynomial joint test. The profile is fixed so that \(\mathcal E_N(\mathbf h)\) is a continuous joint-field evaluation; an arbitrary \(N\)-dependent profile would instead require convergence jointly with its energy variable. No unchanged-spin conclusion is asserted here. Such a conclusion in the Gaussian case used the separate independence proof.

The Gaussian-branch conclusions are conditional theorems about the actual critical Ising state. The Gaussian branch itself, the critical power, and a nonzero or unique energy limit are not proved. An independent or vanishing energy sector is consistent with those conclusions. Equation (33) describes a controlled joint deformation without assuming that branch. No positive microscopic thermal response, Gaussian exclusion, susceptibility-scale native growth, or conformal uniqueness follows.

The subsequent [finite-grid localization theorem](../../../../../../../critical-3d-ising-conformal-limit-2/msg/thermal-grid-localization.md), with [independent review](../../../../../../../critical-3d-ising-conformal-limit-2/msg/thermal-grid-localization-review.md), uses only the upper-envelope energy estimates here. It reconstructs the complete weak thermal experiment in total variation from finitely many microscopic grid spins, with one critical conditional kernel shared by all profiles and parameters in the stated class. A grid of \(N^{2+o(1)}\) spins suffices, including for decaying profiles after a stochastic-tail estimate. The result controls the residual energy conditional on that grid; it does not identify the grid likelihood with continuum Gaussian traces or make the grid conditional-mean energy vanish.

## Dated supplement: directional energy collapse

Date: 2026-10-07. The subsequent [anisotropic bond theorem](../../../../../../../critical-3d-ising-conformal-limit-2/msg/anisotropic-bond-variance.md#thermal-normalization), with its [independent review](../../../../../../../critical-3d-ising-conformal-limit-2/msg/anisotropic-bond-variance-review.md#thermal-consequence), strengthens the directional conclusion. Directly in the original critical state, its volume-order variance bound gives
\[
 E|\mathcal E_{N,i}(g)-\mathcal E_{N,j}(g)|^2
 \le C N^{2p-3}\|g\|_2^2\longrightarrow0
 \qquad(1<p<3/2).
\]
This difference estimate uses only the chosen normalization \(\chi_N=N^{3-p}\), not a Gaussian or additional power-law premise. Adding the upper power envelope used for joint tightness here makes all three directional coordinates equal almost surely in every joint energy-field limit.

Retaining that upper power envelope, for a fixed Schwartz profile with \(\sum_i g_i=0\) pointwise, cell averaging preserves that equality. The total normalized thermal insertion then has \(L^2\) norm \(O(N^{p-3/2})\). The weighted exponential estimate above and the exact summable-interaction density give full microscopic total-variation distance \(O(N^{p-3/2})\) for each sufficiently small fixed signed perturbation parameter. Thus the deformation in (33) is trivial for these trace-free profiles without assuming Gaussianity or energy-spin independence. This conclusion does not make the common scalar energy field vanish.
