# An exact Hermite residual, a labelled current defect, and a density-denominator boundary

**Unit:** Ising 3.3.5. **Development:** 61. **Date:** 2026-10-12 UTC.
**Author:** /root/higher_energy_oct12. Root selected the positive-time Hermite/connected-cancellation question, supplied author-side discussion of the resulting identities and counterexample, and handles separate author intake. At this author freeze there are **zero complete nonauthor review votes for this manuscript**.

This manuscript establishes three finite statements. The original nonlinear residual has an exact convergent Gaussian-Hermite expansion after multiplication by its actual density. Every coefficient in that expansion is an original-moment Stein defect whose sign and repeated-pin current formula have a direct proof. A fully source-active independent-spin family then shows that deleting the actual density denominator can destroy every relative bound by the initial fourth tensor, even though the true residual in the same family obeys such a relative bound.

The counterexample concerns a proposed intermediate Gaussian \(L^2\) estimate on a finite adapted model class. It is **not** a counterexample to the prescribed three-dimensional critical state, its Gaussian \(w_R,q_R\), RF39, or any original scaling-limit requirement. The connected cancellation needed to pay the same actual-density or original \(\Pi_0\) fee remains **OPEN**. The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 1. The fixed finite experiment and PM's deterministic source

Let \(\Lambda\) be a finite loopless pair-Ising graph with finite couplings \(J_e\ge0\), zero external field and free boundary. Let
\[
 X=\sum_{x\in\Lambda}w_x\sigma_x,\qquad w_x\ge0.
\]
Observe a fixed set of physical vertices with original rates \(q_i\ge0\). Zero-rate coordinates may remain as independent pure noise; below \(I=\{i:q_i>0\}\) only removes their zero tensor slots. The source retains every unobserved coefficient. Write
\[
 s_i=\sqrt{q_i}\sigma_i,\quad Q=\sum_{i\in I}q_i=|s(\sigma)|^2,\quad
 A=E_0ss^{\mathsf T},\quad f=E_0[Xs],\quad
 F_i=E_0[X\sigma_i],\quad q_iF_i\le w_i.
 \tag{HV1}
\]
All expectations without a posterior subscript refer to this zero-field prior. For \(T\ge0\), take the original fixed-time record
\[
 Y_T=\sqrt T\,s+G,\qquad G\sim N(0,I_{|I|})
\]
independent of the spin sample, and keep its actual signal-plus-noise law. Put
\[
 b_T=(I+TA)^{-1}f,\qquad Z_T=X-T\,b_T\cdot s.
 \tag{HV2}
\]
The matrix inverse exists for every \(T\ge0\), because \(A\) is a covariance matrix. The optimal linear predictor of \(X\) from \(Y_T\) is
\[
 \ell_T(Y_T)=\sqrt T\,b_T\cdot Y_T,
\]
as \(\operatorname{Cov}(Y_T)=I+TA\) and \(E[XY_T]=\sqrt T f\). Define the original nonlinear residual energy
\[
 N_X(T)=E_{\rm actual}
      [E(X\mid Y_T)-\ell_T(Y_T)]^2.
 \tag{HV3}
\]
This is PM's \(N(T)=P_G(T)-P_{\rm lin}(T)\), without a change of observation strength or source normalization.

For clarity, PM's moving source is \(X_{T,u}=X-(T-u)b_T\cdot s\). Thus the deterministic \(Z_T\) in HV2 is exactly \(X_{T,0}\), not the terminal \(X_{T,T}=X\). The zero-field source cross covariance satisfies
\[
 E[Z_Ts]=f-TA b_T=b_T.
 \tag{HV4}
\]
This equality is responsible for the exact cancellation of the first Hermite degree below.

Here is the source-cube argument, including the endpoint. A positive-coupling component with no source coefficient factors from \(X\); its \(F_i\) and \(f_i\) vanish. Conversely, if \(F_i=0\), the nonnegative two-point current expansion and a positive-weight current on any positive-coupling path show that no such path can connect \(i\) to a site with positive \(w_x\). Such components are exactly source-free. They remain in the experiment; \(b_T\) is zero on their block.

On \(I_*=\{i:q_i>0,F_i>0\}\), one has \(f_i>0\) and
\[
 (Af)_i=\sqrt{q_i}\sum_{j\in I_*}q_jF_jG_{ij}
 \le\sqrt{q_i}\sum_xw_xG_{ix}=f_i.
\]
Here \(G_{ij}=E\sigma_i\sigma_j\ge0\). The symmetric nonnegative Schur test gives \(\|A_*\|\le1\). For \(0\le T<1\), the grouped series
\[
 b_T=\sum_{r\ge0}T^{2r}A_*^{2r}(f-TA_*f)\ge0
\]
converges on this block. The resolvent identity gives \(f-b_T=TA_*b_T\ge0\). Continuity of the finite inverse at \(T=1\) extends \(0\le b_T\le f\) to \(0\le T\le1\). Since \(\sqrt{q_i}(b_T)_i\le q_iF_i\le w_i\),
\[
 \boxed{\quad
 Z_T=\sum_xz_{T,x}\sigma_x,\qquad
 (1-T)w_x\le z_{T,x}\le w_x,\qquad 0\le T\le1 .
 \quad}
 \tag{HV5}
\]
Off the observation set \(z_{T,x}=w_x\). This reproduces PM17 at \(u=0\), whose endpoint \(T=1\) already uses finite continuity. No claim about the posterior cumulant order of two different cube sources is made. The full \(A\) may have a source-free block with norm greater than one; only the source-active block is used in this Schur argument.

If \(I_*=\varnothing\), the source is independent of all observations and the residual is zero. If every rate is zero, the following formulas have their direct zero-observation meaning. No division by \(F_i\), \(V=EX^2\), or an initial tensor energy is needed.

## 2. Exact actual-density numerator

Let \(\varphi(y)\) be the standard Gaussian density on \(\mathbb R^{|I|}\). Define
\[
 \begin{split}
 d_T(y)&=E\exp\{\sqrt T\,y\cdot s-TQ/2\},\\
 n_T(y)&=E[X\exp\{\sqrt T\,y\cdot s-TQ/2\}],\\
 r_T(y)&=n_T(y)-\sqrt T\,(b_T\cdot y)d_T(y).
 \end{split}
 \tag{HV6}
\]
These lower-case \(d_T,r_T\) denote a density ratio and its residual numerator; they are distinct from PM's notation for its random terminal residual.

Gaussian completion gives the actual density \(p_T(y)=\varphi(y)d_T(y)\). It is strictly positive, and \(\int\varphi d_T=1\). Bayes' rule gives \(E(X\mid Y_T=y)=n_T(y)/d_T(y)\). Consequently
\[
 \boxed{\quad
 N_X(T)=\int_{\mathbb R^{|I|}}\varphi(y)
                   \frac{r_T(y)^2}{d_T(y)}\,dy .
 \quad}
 \tag{HV7}
\]
There is one actual density in this identity. Replacing the denominator by one changes the norm. Its finite integral exists: the posterior mean is bounded by \(\|X\|_\infty\), the optimal linear predictor has a finite second moment, and their actual difference is square integrable. At \(T=0\), \(d_0=1\), \(n_0=r_0=0\), so \(N_X(0)=0\).

## 3. Gaussian-Hermite tensors and a complete \(L^2\) justification

Use probabilists' Hermite tensors, defined by the generating identity
\[
 e^{u\cdot y-|u|^2/2}
 =\sum_{k\ge0}\frac1{k!}\,
       u^{\otimes k}:H_k(y).
 \tag{HV8}
\]
The degree-zero tensor is one. A colon contracts the full ordered tuple in \(I^k\). All coefficient tensors below are symmetric in their occurrence slots; every repeated physical coordinate remains included.

For symmetric real tensors \(B_k,C_l\), Gaussian integration of two generating functions gives
\[
 E_G e^{u\cdot G-|u|^2/2}e^{v\cdot G-|v|^2/2}=e^{u\cdot v},
\]
and therefore, by differentiating at zero,
\[
 E_G[(B_k:H_k(G))(C_l:H_l(G))]
 =\mathbf1_{\{k=l\}}\,k!\,\langle B_k,C_k\rangle_{\rm HS}.
 \tag{HV9}
\]
The factor \(k!\) follows because every bijection between the two sets of occurrence slots contributes the same contraction of symmetric tensors. It is unchanged by physical collisions.

For any bounded spin observable \(U\), put \(M_k(U)=E[U s^{\otimes k}]\), and write \(M_k=M_k(1)\), \(M_0=1\). The deterministic norm bound is
\[
 \|M_k(U)\|_{\rm HS}\le\|U\|_\infty Q^{k/2}.
\]
Thus, for each fixed finite graph and finite \(T\),
\[
 \sum_{k\ge0}
 \left\|\frac{T^{k/2}}{k!}M_k(U):H_k\right\|_{L^2(\varphi)}
 \le\|U\|_\infty
       \sum_{k\ge0}\sqrt{\frac{(TQ)^k}{k!}}<\infty.
 \tag{HV10}
\]
The ratio of successive scalar summands tends to zero. This is a hand convergence proof, with \(Q\) finite; it is not a dimension-uniform bound.

For each spin atom HV8 is its pointwise entire generating series. There are finitely many atoms, so averaging that series agrees pointwise with the desired exponential mixture. Absolute \(L^2\) convergence from HV10 identifies the same limit in \(L^2(\varphi)\), for example by an almost-everywhere convergent subsequence. Hence
\[
 d_T=\sum_{k\ge0}\frac{T^{k/2}}{k!}M_k:H_k,\qquad
 n_T=\sum_{k\ge0}\frac{T^{k/2}}{k!}M_k(X):H_k
\]
are rigorously valid \(L^2(\varphi)\) expansions.

Multiplication by \(b_T\cdot y\) also preserves the convergence needed here. Differentiating HV8 gives the occurrence identity
\[
 y_\ell H_{i_1\ldots i_k}
 =H_{\ell i_1\ldots i_k}
       +\sum_{a=1}^k\mathbf1_{\{\ell=i_a\}}
                   H_{i_1\ldots\widehat{i_a}\ldots i_k}.
 \tag{HV11}
\]
The two pieces have degrees \(k+1\) and \(k-1\). If \(M\) is a symmetric \(k\)-tensor and \(b\) is fixed, the symmetrized creation tensor has norm at most \(\|b\|\|M\|\), and the contraction tensor has norm at most the same quantity. Applying HV9 to the two pieces gives the sufficient bound
\[
 \left\|(b\cdot y)\frac{T^{k/2}}{k!}(M:H_k)\right\|_{L^2(\varphi)}^2
 \le 2(2k+1)\|b\|^2\|M\|^2\frac{T^k}{k!}.
 \tag{HV12}
\]
The \(k=0\) annihilation piece is absent. For \(M=M_k\), the square roots of the right side are summable by the same ratio argument, with a polynomial factor in \(k\). Therefore the multiplied series converges absolutely in \(L^2\), and its pointwise value is \((b_T\cdot y)d_T(y)\). Reindexing and combining its two degree contributions are legitimate. No completeness theorem for an unspecified function class is needed.

## 4. The exact residual coefficients

For a deterministic spin source \(Z\) define its original-moment Stein defect tensor
\[
 {\cal S}_k(Z)_{i_1\ldots i_k}
 =E[Zs_{i_1}\cdots s_{i_k}]
  -\sum_{a=1}^k E[Zs_{i_a}]\,
                    E\!\prod_{c\ne a}s_{i_c}.
 \tag{HV13}
\]
This definition uses ordinary prior moments. For \(k\ge5\) it is not a single higher truncated cumulant.

To find the degree-\(k\) coefficient of \(r_T\), the creation term in HV11 contributes
\[
 \sum_{a=1}^k(b_T)_{i_a}M_{k-1}(i_1,\ldots,\widehat{i_a},\ldots,i_k).
\]
The annihilation term from degree \(k+1\) contributes
\[
 T\sum_j(b_T)_jM_{k+1}(j,i_1,\ldots,i_k).
\]
All factorials are accounted for by the \(k\) possible creation positions and \(k+1\) annihilation positions. Subtracting the latter from \(M_k(X)\) gives \(M_k(Z_T)\), and HV4 identifies the remaining first-leg coefficient with \(E[Z_Ts_{i_a}]\). Thus
\[
 \boxed{\quad
 r_T(y)=
 \sum_{\substack{k\ge3\\k\ {\rm odd}}}
       \frac{T^{k/2}}{k!}\,{\cal S}_k(Z_T):H_k(y)
 \quad\hbox{in }L^2(\varphi).
 \quad}
 \tag{HV14}
\]
Even degrees vanish by global spin flip. The degree-one coefficient vanishes exactly by HV4. Degree zero is also zero. HV14 holds algebraically for every finite \(T\ge0\); the nonnegative-source interpretation of \(Z_T\) is restricted to \(0\le T\le1\) under HV1.

Orthogonality and the already justified convergence give the exact unweighted Gaussian identity
\[
 \boxed{\quad
 \int\varphi r_T^2
 =\sum_{\substack{k\ge3\\k\ {\rm odd}}}
          \frac{T^k}{k!}\|{\cal S}_k(Z_T)\|_{\rm HS}^2 .
 \quad}
 \tag{HV15}
\]
The coefficients depend on the fixed terminal \(T\) through \(Z_T\). This is an expansion in Gaussian Hermite degree, not a Taylor expansion of the actual function \(T\mapsto N_X(T)\). In particular HV15 does not remove the \(d_T\) denominator from HV7.

For degree three the moment formula is exactly
\[
 {\cal S}_3(Z_T)=\kappa_{4,0}(Z_T,s^{\otimes3}).
 \tag{HV16}
\]
The next section proves its nonpositive physical sign directly, together with the sign of every odd defect.

## 5. A source-full-current plus vacuum identity with repeated labels

For a physical occurrence list \(L=(x_1,\ldots,x_m)\), let \(\partial L\) be the subset of vertices with odd multiplicity and put \(m(L)=E\prod_{a=1}^m\sigma_{x_a}\), \(m(\varnothing)=1\). Different occurrences at the same vertex remain different labels in all sums.

For a current \(n\in\mathbb N^{E(\Lambda)}\), write
\[
 w_J(n)=\prod_e\frac{J_e^{n_e}}{n_e!},\qquad
 Z(A)=\sum_{\partial n=A}w_J(n),\qquad Z_0=Z(\varnothing).
\]
The normalized spin partition uses \(2^{-|\Lambda|}\) counting measure. Expanding each edge exponential and summing the spins proves \(m(L)=Z(\partial L)/Z_0\). It also proves \(G_{xy}\ge0\), including \(G_{xx}=1\). Zero-coupling edges carry only zero current in positive-weight terms.

Fix a marked physical source \(x\), and an odd number \(k\ge1\) of ordinary occurrence labels \(L=(i_1,\ldots,i_k)\). Define the physical defect
\[
 S_{k,x}(L)=m(x,L)-\sum_{a=1}^kG_{x i_a}\,m(L\setminus a).
 \tag{HV17}
\]
Use the unnormalized pair of currents with boundaries
\[
 \partial n_1=\partial(x,L),\qquad \partial n_2=\varnothing .
\]
The graph of their positive union includes every original vertex, so an isolated marked root has its singleton component. Let
\[
 K_x(n_1+n_2;L)
   =\sum_{a=1}^k\mathbf1_{\{x\leftrightarrow i_a
                                      \text{ in }n_1+n_2\}}.
\]
It counts ordinary occurrences, not distinct sites. The convention \(x\leftrightarrow x\) is always true.

Here is the complete switching argument used for each occurrence \(a\). Fix the total current \(N=n_1+n_2\), label its \(N_e\) copies of each physical edge, and color every copy red or blue. A colored configuration has common weight \(\prod_eJ_e^{N_e}/N_e!\). Summing over the \(\binom{N_e}{(n_1)_e}\) colorings recovers \(w_J(n_1)w_J(n_2)\).

On the event \(x\leftrightarrow i_a\), choose a simple \(x\)-to-\(i_a\) path by a fixed ordering of vertices, edges and copies depending only on \(N\), not on colors. Flip the colors of its copies. The red boundary changes from \(\partial(x,L)\) to \(\partial(L\setminus a)\); the blue boundary changes from empty to \(\{x\}\mathbin{\triangle}\{i_a\}\). The map preserves total \(N\), weight and the chosen path, and is its own inverse. In the target configuration the blue current with two distinct sources necessarily contains a path between them, so the connectivity event is automatic. If \(x=i_a\), take the empty path; both source toggles cancel and connectivity is automatic under the marked-root convention. All other collisions are handled by the same parity operation while retaining the occurrence index \(a\).

Summing this weight-preserving bijection proves
\[
 G_{x i_a}m(L\setminus a)
 =\frac1{Z_0^2}
   \sum_{\substack{\partial n_1=\partial(x,L)\\
                   \partial n_2=\varnothing}}
   w_J(n_1)w_J(n_2)\,
                 \mathbf1_{\{x\leftrightarrow i_a\}}.
 \tag{HV18}
\]
All sums converge absolutely; alternatively, each nonnegative reordering is justified directly. Summing over the \(k\) occurrence labels and subtracting the same pair sum without a connectivity factor gives
\[
 \boxed{\quad
 -S_{k,x}(L)=\frac1{Z_0^2}
   \sum_{\substack{\partial n_1=\partial(x,L)\\
                   \partial n_2=\varnothing}}
       w_J(n_1)w_J(n_2)\,[K_x(n_1+n_2;L)-1]\ge0 .
 \quad}
 \tag{HV19}
\]
To justify the sign, each component of the union has an even number of current sources. Thus it contains an even total number of labelled physical occurrences from \((x,L)\), since multiplicities reduce to exactly those current parities. The component containing the marked occurrence \(x\) has \(1+K_x\) labels, so \(K_x\) is an odd positive integer. This remains true when sources cancel at repeated physical positions or all currents at the marked root vanish.

For \(k=1\), \(K_x=1\) on every positive-weight term and the defect is zero. For \(k=3\), \(K_x-1\) is two precisely when all four marked occurrences lie in the same complete union component, and is zero otherwise. Hence \(S_{3,x}=\kappa_4(\sigma_x,\sigma_{i_1},\sigma_{i_2},\sigma_{i_3})\le0\), with every repeated-pin channel included.

For \(Z=\sum_xz_x\sigma_x\), \(z_x\ge0\), multilinearity gives
\[
 {\cal S}_k(Z)_{i_1\ldots i_k}
 =\left(\prod_{a=1}^k\sqrt{q_{i_a}}\right)
                     \sum_x z_x S_{k,x}(i_1,\ldots,i_k)\le0.
 \tag{HV20}
\]
No normalized component law or division by a possibly zero source mass has been introduced. The auxiliary source-full-current pair in HV18--19 is specified for its \(k+1\) labels; it is not silently substituted for the original source-pair \(\mathcal Q_k\) or the Gram-biased \(\Pi_0\) law in RP.

Combining HV5, HV16 and the \(k=3\) case yields, for \(0\le T\le1\),
\[
 0\le-\kappa_4(Z_T,s^{\otimes3})
       \le-\kappa_4(X,s^{\otimes3})\quad\hbox{entrywise},
\]
\[
 \frac{T^3}{3!}\|{\cal S}_3(Z_T)\|_{\rm HS}^2
       \le\frac{T^3}{6}{\cal T}_0,\qquad
 {\cal T}_0=\|\kappa_4(X,s^{\otimes3})\|_{\rm HS}^2.
 \tag{HV21}
\]
This pays the lowest unweighted Hermite degree only. For larger odd \(k\), HV19 gives the nonnegative factor \(K_x-1\); it does not here bound its complete tensor square by \({\cal T}_0\).

## 6. A fully source-active finite family

Fix \(0<T\le1\). For every integer \(N\ge1\), take \(N+1\) independent unbiased spins, with all pair couplings zero, and observe every spin. Define
\[
 \varepsilon=N^{-1/3},\qquad
 w_0=q_0=1,\qquad
 w_i=q_i=\varepsilon\ (1\le i\le N),\qquad
 X_N=\sigma_0+\varepsilon\sum_{i=1}^N\sigma_i .
 \tag{HV22}
\]
This is a finite ferromagnetic model with finite couplings. At an independent site \(F_i=w_i\), hence \(q_iF_i=w_i^2\le w_i\), and every site has \(q_iF_i>0\). There is no source-free component to remove. Its covariance is diagonal with entries \(q_i\), so \(\rho=1\).

Independence makes a one-source fourth cumulant zero unless its source occurrence and all three observation occurrences belong to the same site. Since \(\kappa_4(\sigma,\sigma,\sigma,\sigma)=1-3=-2\),
\[
 {\cal T}_{0,N}
 =4\sum_{i=0}^Nw_i^2q_i^3
 =4(1+N\varepsilon^5)
 =4(1+N^{-2/3})\longrightarrow4 .
 \tag{HV23}
\]
Thus the original complete ordered fourth energy stays bounded and bounded away from zero. The variance \(V_N=1+N\varepsilon^2\) is not used as a replacement payment.

For one unit source spin at Gaussian strength \(a\ge0\), write
\[
 \begin{split}
 d_a^{\rm bin}(y)&=e^{-a/2}\cosh(\sqrt a\,y),\\
 r_a^{\rm bin}(y)&=e^{-a/2}
       \left[\sinh(\sqrt a\,y)
        -\frac{\sqrt a}{1+a}y\cosh(\sqrt a\,y)\right],\\
 n_{\rm bin}(a)&=
 E_{\sigma,G}\left[
    \tanh(a\sigma+\sqrt a\,G)
       -\frac{a\sigma+\sqrt a\,G}{1+a}\right]^2 .
 \end{split}
 \tag{HV24}
\]
These are the exact density ratio, residual numerator and actual nonlinear residual energy of that single-spin experiment. The optimal linear coefficient is \(\sqrt a/(1+a)\). Its density is even and its numerator is odd. At \(a=0\), \(d_0^{\rm bin}=1\), \(r_0^{\rm bin}=0\) and \(n_{\rm bin}(0)=0\).

Gaussian completion and \(\cosh^2 u=(1+\cosh 2u)/2\) give
\[
 \int\varphi_1d_a^{\rm bin}=1,\qquad
 \|d_a^{\rm bin}\|_{L^2(\varphi_1)}^2
 =\frac{e^{-a}}2(1+e^{2a})=\cosh a.
 \tag{HV25}
\]
For \(a>0\), \(r_a^{\rm bin}\) is not the zero function. Indeed its derivative at \(y=0\) is \(e^{-a/2}\sqrt a\,a/(1+a)>0\). Therefore \(c_T:=\|r_T^{\rm bin}\|_{L^2(\varphi_1)}^2>0\) for the fixed \(T>0\).

Set \(a=T\varepsilon\). Independence yields the full density and residual numerator exactly:
\[
 d_{T,N}(y)=d_T^{\rm bin}(y_0)\prod_{i=1}^Nd_a^{\rm bin}(y_i),
\]
\[
 \begin{split}
 r_{T,N}(y)={}&r_T^{\rm bin}(y_0)
                       \prod_{i=1}^Nd_a^{\rm bin}(y_i)\\
 &+\varepsilon d_T^{\rm bin}(y_0)
      \sum_{i=1}^N r_a^{\rm bin}(y_i)
                        \prod_{\substack{1\le j\le N\\j\ne i}}
                                      d_a^{\rm bin}(y_j).
 \end{split}
 \tag{HV26}
\]
For example, the full optimal predictor splits because \(A\) is diagonal: the root coefficient is \(\sqrt T/(1+T)\), and each background source has coefficient \(\varepsilon\sqrt a/(1+a)\). Thus HV26 includes exactly the original optimal linear subtraction.

Each displayed summand in HV26 is odd in one coordinate and even in every other coordinate. Distinct summands are therefore orthogonal in the product standard Gaussian space. Consequently
\[
 \begin{split}
 \|r_{T,N}\|_{L^2(\varphi)}^2
 ={}&c_T(\cosh a)^N\\
 &+N\varepsilon^2(\cosh T)
          \|r_a^{\rm bin}\|_{L^2(\varphi_1)}^2
                         (\cosh a)^{N-1}\\
 \ge{}&c_T\cosh(T\varepsilon)^N\\
 \ge{}&c_T\left[1+\frac{T^2}{2}N\varepsilon^2\right]
       =c_T\left[1+\frac{T^2}{2}N^{1/3}\right].
 \end{split}
 \tag{HV27}
\]
The last line uses \(\cosh u\ge1+u^2/2\) and \((1+x)^N\ge1+Nx\) for \(x\ge0\); no numerical asymptotic or program is needed. Combining HV23 and HV27 proves
\[
 \boxed{\quad
 \frac{\int\varphi r_{T,N}^2}{{\cal T}_{0,N}}
        \longrightarrow\infty,\qquad 0<T\le1\hbox{ fixed}.
 \quad}
 \tag{HV28}
\]
In particular there is no finite graph-independent \(C(T)\) bounding the unweighted numerator energy by \(C(T){\cal T}_0\) throughout the finite class satisfying HV1, even when every component is source-active.

## 7. The same actual denominator cancels the background factors

Retain \(d_{T,N}\) in HV7. Dividing HV26 by that density gives the actual residual as the sum of the separate one-spin residual functions. The actual output law is a product, each summand has mean zero by its oddness under its own even density, and the components are independent. Thus the true energy is
\[
 \boxed{\quad
 N_{X_N}(T)=n_{\rm bin}(T)+N\varepsilon^2n_{\rm bin}(T\varepsilon).
 \quad}
 \tag{HV29}
\]
Equivalently, in the root term of \(\int\varphi r_{T,N}^2/d_{T,N}\), every background factor is \(d_a^{\rm bin}\), whose integral is one by HV25, instead of \((d_a^{\rm bin})^2\), whose integral is \(\cosh a\). Cross terms vanish after the same division because each one-spin residual has zero actual mean. This is an exact cancellation under the same actual density.

For completeness, the bound quoted here for the binary energy has a direct hand proof. For every real \(h\),
\[
 |\tanh h-h|
 =\left|\int_0^h-\tanh^2 v\,dv\right|
 \le |h|^3/3.
\]
Hence, for \(0\le a\le1\),
\[
 \left|\tanh h-\frac{h}{1+a}\right|^2
 \le\frac29|h|^6+2a^2|h|^2 .
\]
With \(h=a\sigma+\sqrt a\,G\), symmetry and the elementary standard Gaussian moments \(EG^2=1\), \(EG^4=3\), \(EG^6=15\) give
\[
 E h^2=a+a^2\le2a,\qquad
 E h^6=15a^3+45a^4+15a^5+a^6\le76a^3.
\]
These Gaussian moments follow by integration by parts in their defining one-dimensional integrals. Substitution yields
\[
 \boxed{\quad
 n_{\rm bin}(a)\le\left(\frac{152}{9}+4\right)a^3
                 =\frac{188}{9}a^3,\qquad0\le a\le1 .
 \quad}
 \tag{HV30}
\]
No optimality of \(188/9\) is asserted. Since \(a=T\varepsilon\le1\), HV29--30 imply
\[
 N_{X_N}(T)
 \le\frac{188}{9}T^3(1+N\varepsilon^5)
 =\frac{47}{9}T^3{\cal T}_{0,N},
 \tag{HV31}
\]
and the background part alone is at most \((188/9)T^3N^{-2/3}\), tending to zero. Thus the bad Gaussian numerator norm in HV28 is a failure of that intermediate norm replacement, while the actual residual in this family is uniformly paid at the original fourth-energy scale.

## 8. What this supplies and what remains unresolved

HV14--15 give a genuine convergent finite-graph expansion of the residual numerator. Its coefficients are raw-moment defects with the exact labelled current representation HV19. The first possible Hermite degree is three and has the direct source-cube payment HV21. None of these statements differentiates a mixed-field pointwise cumulant inequality.

The unresolved connected step is concrete. For higher odd \(k\), selecting three additional marked occurrences from the root component of HV19 does not by itself factor its current sum into a four-point defect and an independent pairing of the remaining pins. After switching to a four-source current plus a remaining-source current, the remaining current can still supply part of the root connectivity. That event has not been removed or paid here.

Even a proof of an upper bound for such higher raw-moment defects would still have to respect the \(d_T\) denominator in HV7, or establish an exact connected cancellation before estimating. HV28 rules out a uniform shortcut through the whole unweighted Gaussian numerator norm. It does not rule out a connected Gaussian expansion, a different useful norm, a direct actual-law estimate, or a paid same-\(\Pi_0\) argument.

The counterexample is the explicitly defined finite independent-spin family HV22. Its weights are not the prescribed full Gaussian \(w_R\), its spin state is not the three-dimensional critical state, and no mesh or scale limit of that state is being taken. There is no conclusion here that the original \(q_R\) calibration, RP5 or RF39 fails. There is also no assertion that the current law used for HV19 can replace RP's original Gram-biased law.

No positive-time eighth-energy relative bound is established. No full-observation or fixed-real-\(R\) limit of HV14--15 is claimed; their \(L^2\) convergence proof fixes the finite graph and its \(Q\). RF39, the original moving-Hessian/Gram payment, fixed non-Gaussian amplitude, pure-power normalization, all-real-mesh uniqueness, full OS/smooth-kernel requirements and special conformal covariance remain separate **OPEN** requirements.

## 9. Sources and author process

PM1--10 and PM17 identify the same actual finite experiment, optimal terminal predictor and source \(Z_T=X_{T,0}\). These elementary interfaces are reproduced above, with their normalizations and finite endpoint interpretation. PM's full historical analytic proof stack is not re-certified here. RP's complete finite density representation was read to retain its common-output and denominator distinction; RM's bounded root-mass discussion was context only. RF39 is the current target, not an assumption or conclusion of the new proof.

The Hermite generating, orthogonality, recurrence and convergence arguments, the fixed-total-current color-path bijection, the independent-spin factorization and the binary sixth-moment bound are given explicitly in this manuscript. No newly adopted external primary theorem is needed for them. Development 57's pure sixth frames and Development 59's all-order monotonicity candidate are not mathematical inputs of HV1--31. The proof does not rely on an unreviewed high-order sign theorem or on a numerical enumeration.

All mathematics, tensor coefficients, current multiplicities, inequalities and limits in this manuscript were derived and checked by hand. Code was used only for text reading/writing, UTF-8, JSON, paths, line endings and hashes. No symbolic, numerical, simulation, mathematical enumeration, proof-test program or legacy helper was used. Only the two new authorized Development 61 author paths are written; no reviewed or older file, other unit, root guide, human STATUS or Git reference is modified by this author.

The accompanying source record binds the actual readings and final text identity. At this author freeze the complete new manuscript has been reread, but no self-check or root author intake counts as a nonauthor review. Root manages eventual publication. The old session backend's termination and complete recovery of its unpublished work remain UNKNOWN.
