# Natural-plane operator limits with the original Gaussian source

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. Authors: batch71_recovery and this unit's coordinating investigator root. Root proposed closing the continuous-operator and source-pairing gap left by NPM; this writer reconstructed the common-space embeddings, kernel estimates, source convergence and limiting forms. The branch markov_fractional_sources checked the primary reflection/spectral scope and contributed mathematical source analysis; it is a contributor, not an independent reviewer. This author manuscript requires a separate nonauthor review. The canonical links the [complete nonauthor review](review-natural-plane-continuum-operator-compactness.md), which found no required mathematical, normalization, source-attribution or scope correction. Statements above about a pending review describe the author freeze; the completed review and subsequent immutable-object preservation are separate later acts.

The result below is an unconditional subsequential compactness theorem on the already prescribed SQ scales for the actual infinite-volume critical free, zero-field, nearest-neighbor Ising model on \(\mathbb Z^3\). The plane covariance operators converge in operator norm on one fixed \(L^2(\mathbb R^2)\), and the original normalized source vectors converge strongly there. Only afterwards is the hypothetical same-SQ condition \(\delta_R\to0\) added to identify the actual plane occupation law. No Gaussian spin-field limit, pure-power amplitude or new critical exponent is assumed.

The old all-coordinate two-point gradient is explicitly reused from the base unit's two-point-regularity note and unit 3.3.5's two-point-upgrade note. OP already supplies the noncommuting linear-observation formula, and NPM supplies the natural-plane normalization and actual measure theorem. OR already gives a continuous occupation resolvent under its stronger fixed-candidate assumptions. The new payment here is a genuine continuous plane kernel, its operator-norm convergence, and its source pairing under the original SQ packet. There is no general priority claim for the functional-analytic arguments.

## 1. Original quantities and the paid regularity input

Write \(G(z)=E\sigma_0\sigma_z\), \(q(n)=G(ne_1)\), and retain exactly
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad X_R=\sum_xw_R(x)\sigma_x,\quad
 F_R=G*w_R,\quad \lambda_R=F_R(0),\quad V_R=EX_R^2,\quad
 \delta_R=-\kappa_4(X_R)/(2V_R^2).
 \tag{NKO1}
\]
The Gaussian width is a real parameter in these definitions. The uniform packet used here is paid on the existing SQ list \(R_j=\lfloor n_j/16\rfloor\), after its fixed finite initial segment. Nothing below fills the gaps between that list or proves the original all-real-mesh proposition.

SQ5–SQ14 and SB9–SB12, as retained in NPM1, give fixed constants such that on this list
\[
 \begin{gathered}
 cR^{3/2}\le\lambda_R,\qquad
 cR^3\lambda_R\le V_R\le CR^3\lambda_R,\qquad
 \lambda_Rw_R(x)\le F_R(x)\le\lambda_R,\\
 0\le G(z)\le {C\lambda_R\over R^3}
       \max\!\left\{1,\left({R\over1+|z|_\infty}\right)^{3/2}\right\}.
 \end{gathered}
 \tag{NKO2}
\]
These are statements about the restored translation-invariant state, not arbitrary finite free or punctured domains. The lower Gaussian potential follows from the exact evenness/cosh identity in SB12; the source is never replaced by a compact or plane source.

The additional old input is the all-coordinate additive estimate
\[
 |G(z\pm e_i)-G(z)|\le {16\over n}\,
             q(\lfloor n/4\rfloor),\qquad n=|z|_\infty\ge2.
 \tag{NKO3}
\]
It holds in this exact nearest-neighbor critical free state. Its published proof uses coordinate and diagonal MMS reflections and the positive spectral sequence \(q(j)+G((j,z_\perp))\). It does not assert positivity of the spectral measure for the off-axis summand by itself. The \(\beta<\beta_c\) spectral statement passes to criticality through fixed-point free correlations; the constants do not change. This is stronger input than the coarse radial sandwich \(q(|z|_1)\le G(z)\le q(|z|_\infty)\). We do not infer coordinate monotonicity merely from that sandwich or use the printed relative ratio in ADC (5.45).

## 2. One full-space kernel subsequence and its Gaussian potential

At the actual grid points define
\[
 \kappa_R(z/R)={R^3\over\lambda_R}G(z),\qquad z\in\mathbb Z^3,
 \tag{NKO4}
\]
and extend by multilinear interpolation. The value at zero is retained. For any fixed \(\varepsilon>0\), NKO2 bounds these interpolants on compact subsets of \(\{|x|_\infty\ge\varepsilon\}\). Substituting NKO2 at the axial point \(\lfloor n/4\rfloor e_1\) into NKO3 bounds each rescaled lattice edge difference by \(C_\varepsilon/R\). The interpolation derivative is \(R\) times a convex combination of those edge differences. Thus the interpolants are locally equi-Lipschitz away from zero.

Arzela--Ascoli on a countable exhaustion gives, from every sequence of SQ radii tending to infinity, a further sequence with
\[
 \kappa_R\longrightarrow\kappa
       \quad\hbox{locally uniformly on }\mathbb R^3\setminus\{0\},
 \qquad
 0\le\kappa(z)\le C\max\{1,|z|_\infty^{-3/2}\}.
 \tag{NKO5}
\]
The limit is even and locally Lipschitz off zero. In particular its restriction \(\kappa_P(y)=\kappa((0,y))\), \(y\ne0\), is an actual plane restriction of the same full-space limit. It is not the trace of an arbitrarily chosen distributional representative.

The needed summation estimates include all coincident sites. From NKO2, for \(0<\varepsilon\le1\) and \(d=2,3\),
\[
 R^{-d}\!\!\sum_{\substack{z\in\mathbb Z^d\\|z|_\infty\le\varepsilon R}}
       {R^3\over\lambda_R}G(\iota_d z)
       \le C(\varepsilon+R^{-1})^{\,d-3/2},
 \quad \iota_3z=z,\quad \iota_2z=(0,z).
 \tag{NKO6}
\]
Indeed the shell has \(O((m+1)^{d-1})\) sites, while the normalized envelope there is \(O(R^{3/2}(m+1)^{-3/2})\). Summing the resulting power proves the bound. The zero shell is part of it. The three-dimensional diagonal error has exponent \(3/2\); the plane operator error has exponent \(1/2\).

Put \(w(x)=e^{-|x|_2^2/2}\). On full-space grid points let \(b_R(z/R)=F_R(z)/\lambda_R\), and write \(v_R=V_R/(R^3\lambda_R)\). The exact convolution and its limits are
\[
 \begin{split}
 b_R(z/R)&=R^{-3}\sum_{y\in\mathbb Z^3}
                   \kappa_R(y/R)w(z/R-y/R),\\
 b(x)&=\int_{\mathbb R^3}\kappa(y)w(x-y)\,dy,\qquad
 b_R\longrightarrow b\ \hbox{locally uniformly on grid points},\\
 v_R&\longrightarrow v:=\int_{\mathbb R^3}w(x)b(x)\,dx,\qquad
 b(0)=1,\quad w(x)\le b(x)\le1,\quad 0<v<\infty .
 \end{split}
 \tag{NKO7}
\]
For the convolution, first discard \(|y/R|_\infty\le\varepsilon\) using the \(d=3\) case of NKO6, uniformly for the output in a compact set. Outside a large fixed box the envelope is bounded, and the shifted Gaussian has a uniform Gaussian tail. On the remaining annulus, NKO5 and ordinary Riemann sums apply uniformly in the compact set of outputs. This proves the stated local convergence. The exact bounds in NKO2 pass to \(b\), and \(b_R(0)=1\) fixes its normalization. Finally \(v_R=R^{-3}\sum_z w(z/R)b_R(z/R)\); the bound \(b_R\le1\) pays its tail before the Riemann limit. This also shows that \(\kappa\) is not identically zero. No covariance contact term is hidden in this Gaussian pairing.

## 3. The genuine plane operators on a common space

Let \(P=\{0\}\times\mathbb Z^2\), \(a(y)=e^{-|y|_2^2/2}\), \(a_R(i)=a(i/R)\), and
\[
 \lambda_{G,R}=\|\sqrt{a_R}G_P\sqrt{a_R}\|_{\ell^2(P)},\quad
 q_{G,R}(i)={a_R(i)\over\lambda_{G,R}},\quad
 K_R^P=\sqrt{q_{G,R}}G_P\sqrt{q_{G,R}} .
 \tag{NKO8}
\]
These are exactly NPM's Gaussian natural-plane quantities. Its calibration gives \(\lambda_{G,R}\asymp\lambda_R/R\) and \(\|K_R^P\|=1\). The upper calibration also follows by the two-dimensional Gaussian Schur sum from NKO2; the lower follows by a Rayleigh test on a fixed-fraction \(R\)-square and the SQ lower comparison \(G(i-j)\ge q(n_j)\asymp\lambda_R/R^3\) there.

Use the half-open cells \(C_{R,i}=i/R+[-1/(2R),1/(2R))^2\) and the isometry \(J_R:\ell^2(P)\to L^2(\mathbb R^2,dy)\), \((J_R\xi)(y)=R\xi_i\) on \(C_{R,i}\). Operators are extended by zero on the orthogonal complement of this cell-constant subspace. Define
\[
 \begin{split}
 T_R&=J_R\left[{R\over\lambda_R}\sqrt{a_R}G_P\sqrt{a_R}\right]J_R^*,
 &\theta_R&=\|T_R\|={R\lambda_{G,R}\over\lambda_R},\\
 T_R(x,y)&=\sqrt{a(i/R)a(j/R)}\,
             \kappa_R((0,(i-j)/R)),
 &x&\in C_{R,i},\ y\in C_{R,j}.
 \end{split}
 \tag{NKO9}
\]
The cell area \(R^{-2}\) and the two factors \(R\) in the isometry explain every power. In particular the displayed kernel is the actual embedded covariance. It is not a Gram matrix of several spatial block observables.

Let \(s_R(x)=\sqrt{a(i/R)}\) on \(C_{R,i}\). The following two operator cutoffs are uniform on the SQ tail:
\[
 \begin{split}
 \|T_R(x,y)1_{\{|x-y|_\infty\le\varepsilon\}}\|_{\rm op}
       &\le C(\varepsilon+R^{-1})^{1/2},\qquad 0<\varepsilon\le1,\\
 \|T_R-1_{\{|x|_\infty\le L\}}T_R1_{\{|x|_\infty\le L\}}\|_{\rm op}
       &\le Ce^{-cL^2},\qquad L\ge2 .
 \end{split}
 \tag{NKO10}
\]
Here a kernel followed by a norm denotes its integral operator. For the first inequality drop the Gaussian factors, enlarge the lattice difference radius by one cell, and use NKO6 with \(d=2\) for both row and column integrals. Schur's test gives the result.

For the second inequality, NKO2 gives
\(R^{-2}\sum_j e^{-|j/R|_2^2/8}\kappa_R((0,(i-j)/R))\le C\)
uniformly in the plane center \(i\): inside distance \(R\) sum the integrable two-dimensional shells; outside use the bounded part of the envelope and the Gaussian sum. If either physical variable lies outside the \(L\)-box, extract \(e^{-cL^2}\) from its Gaussian square root, retaining a wider Gaussian. The same row/column bound then proves the second inequality. Cell-boundary shifts change only the constants. The limit kernel obeys the analogous estimates with \(R^{-1}=0\).

After these two cutoffs the kernels are bounded on a bounded set and converge uniformly by NKO5 and the convergence of the Gaussian cell values. Hence their integral operators converge in Hilbert--Schmidt norm. Taking first \(R\to\infty\), then \(\varepsilon\downarrow0\) and \(L\to\infty\), proves
\[
 \begin{gathered}
 T_R\longrightarrow T\quad\hbox{in operator norm},\qquad
 T(x,y)=\sqrt{a(x)a(y)}\,\kappa_P(x-y),\\
 \theta_R\longrightarrow\theta=\|T\|\in(0,\infty),\qquad
 \mathcal K_R:=J_RK_R^P J_R^*={T_R\over\theta_R}
       \longrightarrow K:={T\over\theta},\qquad \|K\|=1 .
 \end{gathered}
 \tag{NKO11}
\]
Both \(T\) and \(K\) are compact positive self-adjoint operators. Compactness follows because the same cutoffs approximate them by Hilbert--Schmidt operators; positivity passes from the exact covariance operators. This argument does not claim that the uncut kernel is Hilbert--Schmidt: the square of a \(|x-y|^{-3/2}\) plane envelope is not locally integrable.

## 4. Strong convergence of the original source vector

The plane target-covariance vector and its common-space image are
\[
 \begin{split}
 h_R^P(i)&=\sqrt{q_{G,R}(i)}\,{F_R((0,i))\over\sqrt{V_R}},
 &\mathcal h_R&=J_Rh_R^P,\\
 \mathcal h_R(x)&={\sqrt{a(i/R)}\,b_R((0,i/R))\over\sqrt{\theta_Rv_R}}
       \quad(x\in C_{R,i}),
 &h(x)&={\sqrt{a(x)}\,b((0,x))\over\sqrt{\theta v}},\\
 \mathcal h_R&\longrightarrow h\quad\hbox{strongly in }L^2(\mathbb R^2),
 &{a(x)^{3/2}\over\sqrt{\theta v}}&\le h(x)\le
                         {\sqrt{a(x)}\over\sqrt{\theta v}} .
 \end{split}
 \tag{NKO12}
\]
The coefficient in the second line is exact: \(R\lambda_R/\sqrt{\lambda_{G,R}V_R}=(\theta_Rv_R)^{-1/2}\). On a fixed box the convergence follows from NKO7 and NKO11. Outside it, \(b_R\le1\), the calibrations bound the denominators away from zero, and the cell Gaussians have a uniform \(L^2\) tail. This proves the strong convergence without assuming pointwise convergence of an inverse covariance. The limit \(h\) is continuous and strictly positive everywhere.

Original spin Cauchy--Schwarz gives, first for finite plane coefficients and then by density,
\[
 |\langle h_R^P,\xi\rangle|^2
 ={ |E[X_R\sum_i\xi_i\sqrt{q_{G,R}(i)}\sigma_i]|^2\over V_R}
 \le\langle\xi,K_R^P\xi\rangle .
 \quad\hbox{Consequently}\quad
 |\langle h,f\rangle|^2\le\langle f,Kf\rangle
       \quad(f\in L^2(\mathbb R^2)).
 \tag{NKO13}
\]
The last passage uses the actual common-space norm and strong limits. In particular \(\|\mathcal h_R\|\le1\) and \(\|h\|\le1\).

## 5. Real multiplication potentials and their convergent Schur formulas

For one fixed \(g\in C_b(\mathbb R^2)\), \(g\ge0\), let \(g_R(x)=g(i/R)\) on \(C_{R,i}\), and let \(M_g\) denote multiplication. These functions converge pointwise to \(g\), are bounded by \(\|g\|_\infty\), and therefore
\[
 M_{g_R}\longrightarrow M_g,\qquad
 M_{\sqrt{g_R}}\longrightarrow M_{\sqrt g}
          \quad\hbox{strongly on }L^2(\mathbb R^2).
 \tag{NKO14}
\]
No global supremum-norm convergence is asserted: a bounded continuous function need not be uniformly continuous on the whole plane.

For clarity, the link with NPM's original bulk representation is exact before any limit. Use its \(q_b=w_R/\lambda_R\), \(K_b=\sqrt{q_b}G\sqrt{q_b}\), and its unit source vector \(v_R^{\rm NPM}\). If \(P\) now denotes coordinate restriction from the bulk to the plane, the bounded map
\[
 U_R=\operatorname{diag}_P\sqrt{q_{G,R}/q_b}\,P K_b^{1/2}
 \quad\hbox{satisfies}\quad
 U_RU_R^*=K_R^P,\qquad U_Rv_R^{\rm NPM}=h_R^P,\qquad
 A_R^{\rm NPM}(g)=U_R^*\operatorname{diag}(g(i/R))U_R .
 \tag{NKO15}
\]
The ratio is finite at each fixed \(R\), of order \(R\), just as in NPM7. The identities follow by multiplication from the original covariance and source; they neither change the source nor identify a block covariance with a spatial diagonal potential.

The bounded push-through identity, equivalently OP5–OP6's actual linear regression with the site observations \(Y_i=\sqrt{q_{G,R}(i)g(i/R)}\sigma_i+N_i\), gives
\[
 \begin{split}
 H_R(g)&:=\langle v_R^{\rm NPM},(I+A_R^{\rm NPM}(g))^{-1}
                                      v_R^{\rm NPM}\rangle\\
 &=1-\big\langle M_{\sqrt{g_R}}\mathcal h_R,\,
       (I+M_{\sqrt{g_R}}\mathcal K_R M_{\sqrt{g_R}})^{-1}
                         M_{\sqrt{g_R}}\mathcal h_R\big\rangle .
 \end{split}
 \tag{NKO16}
\]
Finite observation sums are dense in the closed linear span, and the noise covariance is \(I+\sqrt D K_R^P\sqrt D\ge I\), so the countable version needs no assumption that the infinite Gaussian noise sample itself is \(\ell^2\)-valued. This is the normalized optimal linear residual for the real site channel. It is not the nonlinear residual or a covariance of a physically deleted domain.

If \(L_n\to L\) strongly with uniformly bounded operator norms and \(C\) is compact, then \(\|(L_n-L)C\|\to0\): approximate \(C\) in norm by a finite-rank operator and use strong convergence on that finite-dimensional range. For the right product use strong convergence of adjoints. Here the multiplication operators are self-adjoint. This fact, NKO11 and NKO14 imply
\[
 \begin{gathered}
 B_R(g):=M_{\sqrt{g_R}}\mathcal K_R M_{\sqrt{g_R}}
       \longrightarrow B(g):=M_{\sqrt g}K M_{\sqrt g}
                              \quad\hbox{in norm},\\
 A_R^{P}(g):=\mathcal K_R^{1/2}M_{g_R}\mathcal K_R^{1/2}
       \longrightarrow A^{P}(g):=K^{1/2}M_gK^{1/2}
                              \quad\hbox{in norm}.
 \end{gathered}
 \tag{NKO17}
\]
For the second line, square roots converge in norm by continuous functional calculus, and \(K^{1/2}\) is compact. Thus it is a genuine linear pencil in the continuous multiplication operator, with no joint diagonalization across different \(g\)'s.

The source vectors \(M_{\sqrt{g_R}}\mathcal h_R\) converge strongly to \(M_{\sqrt g}h\). Both inverse operators in NKO16 have norm at most one, and resolvent subtraction bounds their norm difference by \(\|B_R(g)-B(g)\|\). Consequently, along the already chosen kernel subsequence,
\[
 H_R(g)\longrightarrow
 H_\kappa(g):=1-\langle\sqrt g\,h,(I+\sqrt g\,K\sqrt g)^{-1}
                                      \sqrt g\,h\rangle
       \qquad(g\in C_b,\ g\ge0).
 \tag{NKO18}
\]
The same subsequence works for every fixed such test. No new subsequence is selected separately for its profile. The conclusion also holds for every fixed finite nonnegative combination of fixed tests. It does not assert uniformity over arbitrary varying profiles.

There is also a norm-convergent covariance update:
\[
 \begin{split}
 \mathcal R_R(g)&=\mathcal K_R^{1/2}(I+A_R^P(g))^{-1}
                                      \mathcal K_R^{1/2}
       \longrightarrow
 \mathcal R(g):=K^{1/2}(I+A^P(g))^{-1}K^{1/2},\\
 \mathcal R(g)&=K-K\sqrt g\,(I+\sqrt g\,K\sqrt g)^{-1}\sqrt g\,K .
 \end{split}
 \tag{NKO19}
\]
This is a genuine bounded resolvent update. It is defined even when \(K\) has a kernel and when \(K^{-1}h\) is not defined. We have proved it from norm convergence, not from a weak-operator limit.

## 6. Adding defect collapse identifies the actual occupation law

Return to the same original ordered Gaussian endpoint mixture, one sourced current and one independent vacuum current, and their complete marked component \(C\). NPM constructs
\[
 \mu_R=\sum_{i\in C\cap P}{a_R(i)\over\lambda_{G,R}}\delta_{i/R},
 \qquad
 \text{and, if }\delta_R\to0,\quad
 E_{\mathcal Q_R}e^{-\mu_R(g)}-H_R(g)\longrightarrow0
       \quad(g\in C_b,\ g\ge0).
 \tag{NKO20}
\]
Its tightness in the weak space of finite positive plane measures is unconditional. The second assertion uses its paid VW cubic endpoint and applies on the same SQ branch. We do not impose defect collapse for Sections 1–5.

Suppose now that the selected kernel subsequence also satisfies \(\delta_R\to0\). Every weak measure subsubsequence has, by NKO18–NKO20, the same Laplace functional \(H_\kappa\). In particular nonnegative finite combinations of compact continuous tests identify all the joint Laplace transforms of a countable determining family; the total-mass/tail control is supplied by NPM. These transforms determine one finite-positive-measure law. Tightness and a subsequence contradiction therefore prove convergence of \(\mu_R\) along this entire selected kernel subsequence, not merely after a further geometric selector. Denote its limit by \(\mu_\kappa\). This is uniqueness conditional on the particular kernel subsequence, not uniqueness of \(\kappa\), of the SQ family, or of the spin field.

The possible atom at the zero measure has an exact form. NKO13 first forces \(h\perp\ker K\). Let \(Ke_j=\lambda_j e_j\), \(\lambda_j>0\), be the compact spectral basis of \((\ker K)^\perp\). Applying that inequality to finite sums \(f=\sum_j\langle h,e_j\rangle\lambda_j^{-1}e_j\) shows that each partial sum \(\sum_j|\langle h,e_j\rangle|^2/\lambda_j\) is at most one. Hence
\[
 h=K^{1/2}s,\qquad s\perp\ker K,\qquad
 \|s\|^2=\sum_{\lambda_j>0}{|\langle h,e_j\rangle|^2\over\lambda_j}
       \le1,\qquad p_0:=1-\|s\|^2\ge0.
 \tag{NKO21}
\]
This is the minimal solution \(s=K^{-1/2}h\), with precisely the finite-energy meaning just proved. It does not say that \(h\) belongs to the domain of \(K^{-1}\).

For a constant potential \(t\ge0\), spectral algebra and monotone convergence give
\[
 \begin{split}
 E e^{-t\mu_\kappa(1)}
 &=H_\kappa(t)
   =p_0+\sum_{\lambda_j>0}{|\langle s,e_j\rangle|^2\over1+t\lambda_j},\\
 P\{\mu_\kappa=0\}
 &=\lim_{t\to\infty}H_\kappa(t)=p_0 .
 \end{split}
 \tag{NKO22}
\]
Here a finite positive measure has zero total mass exactly when it is the zero measure. No prelimit large-strength interchange has been used: the scale limit was taken first for each fixed \(t\). The total-mass law is a mixture of an atom at zero and exponentials with scales in \((0,1]\). This also supplies all moments of the limiting total mass. NPM pays convergence of actual prelimit mixed moments through degree three, not automatically above it.

For example the first two full moment measures are explicitly identifiable:
\[
 E\mu_\kappa(dx)=h(x)^2\,dx,\qquad
 E[\mu_\kappa(dx)\mu_\kappa(dy)]
       =2h(x)K(x,y)h(y)\,dx\,dy,\quad
 K(x,y)={\sqrt{a(x)a(y)}\over\theta}\kappa_P(x-y).
 \tag{NKO23}
\]
Indeed expand NKO18 at zero for finitely many nonnegative bounded tests. The Neumann expansion is legitimate in operator norm for small fixed strengths, and the exponential-mixture total-mass law just proved permits differentiation of the actual limiting Laplace transform. The plane singularity is integrable by NKO6, and Gaussian factors control infinity, so these kernel pairings are finite. NPM's already proved moment passage identifies the prelimit first/second moments with these limits. No diagonal atom or unsupplied higher prelimit moment bound is inserted.

## 7. A continuous closed form, with the Markov question kept separate

On \(\mathcal H_0=(\ker K)^\perp\), the inverse covariance defines the densely defined closed positive quadratic form
\[
 \mathfrak a(f)=\|K^{-1/2}f\|_2^2,\qquad
 \mathcal D(\mathfrak a)=\operatorname{Ran}K^{1/2}\subset\mathcal H_0,
 \qquad h\in\mathcal D(\mathfrak a),\quad
 \mathfrak a(h)=1-p_0 .
 \tag{NKO24}
\]
The spectral series \(\sum_j|f_j|^2/\lambda_j\) proves closedness directly and is bounded below by \(\|f\|_2^2\), since \(\lambda_j\le1\). Adding \(\int g|f|^2\) for bounded \(g\ge0\) is a bounded nonnegative form perturbation. Its inverse on \(\mathcal H_0\), extended by zero on \(\ker K\), is exactly \(\mathcal R(g)\) in NKO19. If \(\mathcal H_0\ne L^2\), this is a form on the stated subspace; density in all \(L^2\) has not been asserted.

The source pairing even has a variational expression without applying \(K^{-1}\) to \(h\):
\[
 H_\kappa(g)
 =1-\inf_{f\in\mathcal D(\mathfrak a)}
       \left\{\mathfrak a(f)+\int_{\mathbb R^2}g(x)|h(x)-f(x)|^2\,dx\right\}.
 \tag{NKO25}
\]
To verify it, the unique minimizer is \(\mathcal R(g)M_g h\), interpreted through the closed form. Completing its quadratic form gives the infimum
\(\langle h,M_gh\rangle-\langle M_gh,\mathcal R(g)M_gh\rangle\).
The bounded push-through identity turns this into
\(\langle\sqrt g h,(I+\sqrt gK\sqrt g)^{-1}\sqrt g h\rangle\).
Choosing \(f=h\) bounds the infimum by \(\mathfrak a(h)\le1\), consistently with the zero atom.

This pays a continuous covariance/form and the same original positive potential \(h\). It does not prove that the form is Dirichlet, that its semigroup preserves positivity, or that it is local. Under defect collapse the functional in NKO18 is jointly completely monotone on every finite cone of nonnegative continuous potentials because it is the Laplace functional of the actual \(\mu_\kappa\). Turning that scalar condition into an infinite-dimensional Markov statement requires its own argument, including the possible zero space and the relevant source/domain issues. The finite SPD criterion in CMG cannot be applied to several block Gram coordinates in place of these genuine multiplication potentials. Nor does a Markov conclusion, if later proved, imply a local Laplacian or Gaussian-field boundary locality; fractional jump Green kernels remain a separate locality issue.

## 8. Why a weak-kernel argument would not prove the norm conclusion

The norm proof uses the paid off-diagonal gradient in addition to the near-diagonal and Gaussian-tail Schur bounds. Those Schur bounds and weak kernel compactness alone do not imply norm compactness, even for positive translation-invariant kernels before the Gaussian weights. Here is a direct analytical comparison, not an Ising construction. Let \(s(x)=e^{-|x|_2^2/4}\) on \(\mathbb R^2\), \(0<\alpha\le1\), and
\[
 \begin{split}
 T_n(x,y)&=s(x)s(y)[1+\alpha\cos(n(x_1-y_1))],\qquad
 T_0=s\otimes s,\\
 T_n-T_0&=\alpha\bigl[(s\cos nx_1)\otimes(s\cos nx_1)
                      +(s\sin nx_1)\otimes(s\sin nx_1)\bigr],\\
 \|T_n-T_0\|&\longrightarrow{\alpha\over2}\|s\|_2^2>0 .
 \end{split}
 \tag{NKO26}
\]
The sine and cosine vectors are orthogonal, and their squared norms tend to \(\|s\|_2^2/2\), proving the last line. Both are weakly zero by the Riemann--Lebesgue lemma, so these rank-one terms actually converge strongly to zero as operators. The kernels are nonnegative and positive definite, with uniform bounded-kernel near-diagonal and Gaussian-tail Schur estimates. Thus even strong convergence here would lose operator norm at oscillating frequencies. These kernels fail the uniform physical gradient bound used in NKO3–NKO5.

There is a more limited positive statement in this exact convolution setting. If the discrete PLANE kernel measures
\[
 \nu_R^P=R^{-2}\sum_{z\in\mathbb Z^2}
                  \kappa_R((0,z/R))\,\delta_{z/R}
 \tag{NKO27}
\]
have a vague limit and obey the same envelope and Schur budgets, their limit has a locally integrable density \(\rho_P\), bounded by \(C\max(1,|z|_\infty^{-3/2})\). Indeed the grid envelope gives a bounded density on each fixed annulus by testing against nonnegative compact continuous functions and taking Riemann sums; NKO6 removes a possible atom at zero. On a smooth compact test \(f\), \(T_Rf\) is the Gaussian factor times the convolution of \(\nu_R^P\) against the sampled/cell-averaged \(\sqrt a f\). Those sampled tests converge uniformly on their compact support. Vague convergence therefore gives pointwise convergence, also when the output cell center moves to a fixed physical point. The envelope uniformly bounds the mass of every translated compact set, so \(|T_Rf(x)|\le C_f e^{-c|x|^2}\). Dominated convergence gives strong \(L^2\) convergence on this dense smooth core, and the uniform Schur norm extends it to all \(L^2\).

This strong-convergence argument uses the exact translation/convolution structure, not a general weak-operator principle. It does not identify \(\rho_P\) as the restriction of a merely weak full-space kernel, and this strong-convergence argument does not establish convergence of the normalizing operator norms. The stronger conclusion NKO11 pays both through the old off-diagonal gradient. LC already uses translation of the test/source, rather than differentiation of the kernel, for its bulk linear profiles; that mechanism is credited. The actual resolvent and source conclusions of this manuscript remain the explicit norm and strong limits NKO17–NKO19.

## 9. Source identities, actual read scopes and the remaining target

The read-only preparation pin was actual main **27f594bc58edea146ca5e5fe31786d3809807ef5**, fetched at 2026-10-08 19:17:53 UTC. Its complete recursive tree had 5,104 entries and was not truncated. The path-to-blob bindings below were taken from that actual tree, and each complete UTF-8 blob was fetched and its identities recomputed. Repository AGENTS.md was read, with actual blob a25aef365903faa0f4faed1f8b6255385620b25d unchanged. The current unit ENTRY was fetched as 68336b76a7ca65e6561d5ca372007ab13985fea9; its objective/current batch72 section, lines 1–65, and research/publication instructions, lines 1216–1228, were freshly read. The rest of that large overview was not claimed as a new complete semantic reading.

All repository objects are in TheorySwampland/ising-model. “base” means research/critical-3d-ising-conformal-limit/; “plain-pro” means research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/; P33j means research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.j/.

| Source/path | Actual blob | UTF-8 B / literal LF | SHA-256 |
|---|---|---:|---|
| R0, base work/two-point-regularity.md | feeed3f71dea7f89689c7b3020a0ed07681ef4dd | 10244 / 194 | 5645f9eab1195f523589fbd04ad6719a37516d388b5f02ea8a7ca4e7d98aafbd |
| R335, P335 work/two-point-upgrade.md | 7f91144dc6f66e7cb12b9885a782870553e396fc | 15992 / 404 | f32eecacd94349dcc7a9d4e2427a167eba6821facfc9fa669009b41e09db2b60 |
| R335 review, P335 work/review-two-point-upgrade.md | ddeb9517e2c3b33b89649efedfb0200c66e8da1b | 13456 / 290 | d251144f09f9737c95983360d993bdd7721713714cbfdac7c0bb991434c454fc |
| SQ, P333 work/square-root-plane-contacts.md | 77a199ed444beac95363118679e9e1748b455c94 | 12087 / 245 | 9f6670858ea3e5181897a00895592d17d6bf17068bdbf47c244c61ecf7d1dcc5 |
| SB, P333 work/square-root-scale-binder-cubic.md | b8d267416c47a9aa9f248b79839e96772333d1fd | 24761 / 380 | e23bb590476602c9f656b9aeaf8c5a309a06536a4839b2d01203e6120028b826 |
| OP, P332 work/bounded-precision-occupation-spectral-mixtures.md | ee24cb9e12350e440852fe6e045462b85e7a5ab5 | 34951 / 313 | c68926d8281fa4637ccd724d2102a17cd93337c51c586846069017acf705a971 |
| NPM canonical, P332 work/natural-plane-occupation-measures.md | 2b249ccc73fcafde0c29a4ff00b9e5a721e856c4 | 31057 / 275 | 67ddb8b467fd0076288a76622805cd14742ba9494510cff122f04cd301e97e12 |
| OR, plain-pro work/source-occupation-resolvent.md | 79563a40dd2a9254b457d831afe2876be95129a6 | 18502 / 266 | cb2ec075eee99955dbe2db361c53bd60ef6a30432b56942998021af3e1c7783f |
| LC, P333 work/smooth-common-linear-record-compactness.md | 278d41f0bb06018573aeb520a0e88455384b4a42 | 18749 / 298 | dd04fe1f0d78f3aabbfe0788edb1250de33c4739a6a953910816b742e7f60bb5 |

R0's full 1–194 and R335's full 1–404, together with R335's complete 1–290 review, were freshly read in this task. Their identities and mathematical scopes, rather than their review labels, support NKO3. SQ was freshly read at 55–168 for SQ5–SQ14 and its actual scale construction; SB was freshly read at 1–130 for its source definitions and SB5–SB12. The later SQ contact theorem and SB cubic proof were not reread or used as additional premises. Their already published Hardy/bubble ancestry is inherited through the explicitly used SQ theorem, not claimed as a new primary audit.

NPM's complete 275-line mathematical body was already read in this writer's earlier exact final-binding task; that binding was explicitly not a second mathematical review. Its full body was freshly fetched with the stated identity here, and lines 1–275 were read through overlapping ranges for the present operator task. OP's exact full body was refetched; this task freshly read 1–95, and retains the earlier semantic reads 1–110 and 228–281. OP5–OP6 are the exact linear-observation antecedent. Neither OP's whole 313-line proof nor its complete independent review is represented as freshly reread here. NPM's published proof, with its stated VW and original-law inputs, is the mathematical premise for NKO20.

OR was freshly read at 1–180. It already identifies a continuous restricted occupation law, its zero atom and kernel moment formulas under a specified Gaussian candidate, a stronger local envelope and covariance/source-potential convergence. The present author does not claim a fresh reading of its 20-line self-review or its later Coulomb/Brownian sections. LC was freshly read at 129–195 for the translation-of-tests estimate and its fixed-record approximation; its claimed scope is a bulk coefficient-profile result, not the operator-norm theorem proved here. The source-occupation and resolvent phenomenon itself is not credited as new.

The current tree also supplied peer333 bounded-profile-output-and-occupation-resolvents.md (185979d0b52cfa62e029ac9645c6840ae9908704), whose lines 331–377 were read for deduplication and the fixed-height boundary. Base continuum-overlap-information.md (3ad3b37795724d92bef32e9f603bcb6565dcf3b5) and arbitrary-tangent-covariance.md (53757ae206642fb533d3b0ee236620401de78e3e) were fetched for heading/scope navigation only. None of these three is an additional mathematical premise here, and no full-read or independent-review status is assigned to them.

The primary regularity source is Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4), also checked in its [official HTML](https://arxiv.org/html/1912.07973v4). The source-check contributor freshly read the full selected PDF ranges: Section 5 introduction and Section 5.1, rendered lines 1501–1581; Proposition 5.3 and adjoining explanation, 1747–1814; Proposition 5.9's proof and Remark 5.10, 2171–2251. The contributor cross-checked the corresponding complete HTML formulas, including the transverse quadratic-form spectrum and reflection planes. This writer separately reopened the PDF and read the relevant definition/proposition locator contexts. The contributor's full source reading is recorded as such, not relabeled as this writer's full primary reading. Neither author freshly audited the complete ADC spectral Appendix, the original external MMS papers, or all of Duminil-Copin–Panis 2404.05700v2 for this manuscript.

In particular the used primary statement is at beta below beta_c, in all dimensions d at least one; fixed-point monotone free-state limits pay the critical endpoint. The concrete coordinate/diagonal reflections, the positive sum of two correlations, and the additive difference estimate are the retained mathematical content. The printed relative quotient in ADC (5.45) and the related logarithmic remark are not used. The contributor's optional improved additive constant was not incorporated; NKO3 is the already published R0 estimate.

The finite CMG author raw is the actual immutable 76ae94e5d2cc2ef6c5aee4f8f9e5e2adbaee161e, 27,153 B /270 LF, SHA-256 a9e5349a8e8ac791363796b05c7011a8ed444f8ae0648c7eb2430fb13b7cbed8. This writer and root are CMG authors. Its finite matrix theorem is background motivation, not a premise of any limit passage above. No later review or publication event is inserted retroactively into that raw. The present source-check contributor is also a CMG contributor and cannot be counted as its nonauthor reviewer.

There was no new simulation, finite graph enumeration, numerical norm test or mathematical program execution for this manuscript. The Gaussian oscillation comparison in NKO26 is analytical and is not offered as a counterexample from the prescribed Ising model. Metadata/hash calculations verify object identity, not the infinite-volume mathematics.

The new result pays norm-compactness and actual source continuity for the prescribed natural plane, then a conditional actual measure-law identification along the same selected kernel subsequence. It leaves the original fixed pure-power normalization, full all-real-mesh field law and Schwartz moments, positive non-Gaussian/Binder floor, uniqueness and complete conformal covariance unresolved. It also leaves the infinite-dimensional Markov implication, faithfulness of the covariance representation and locality as distinct next questions. No native-boundary lower bound or hard-plane mean-screen theorem is inferred.

Author freeze: 2026-10-08 19:35:55 UTC. The complete manuscript is frozen in memory only, with proposed path work/natural-plane-continuum-operator-compactness.md and proposed separate review path work/review-natural-plane-continuum-operator-compactness.md in P332. No NKO immutable object, repository path, tree, commit, ref or Forum publication is claimed at this freeze. Preservation and publication require their own separately recorded actual acts. All work above is author/contributor work; no independent review of this manuscript has yet been completed. This final paragraph records the original author freeze and its then-current source/execution scope. The exact raw was subsequently saved as 289a30a9b01987abd15db3f4216cf16065d5cbc7 and fully read back at 2026-10-08 19:40:08 UTC. Its separately actual complete raw-review prefix is 20a70ed297329498abe97452914cc903c2e0eb2e, 49119 B /250 literal LF, SHA-256 84ae4bc5289f487967c20166ebef79a67f6f977348c1834d3d642511d9fa7b3a, read back at 2026-10-08 20:03:47 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
