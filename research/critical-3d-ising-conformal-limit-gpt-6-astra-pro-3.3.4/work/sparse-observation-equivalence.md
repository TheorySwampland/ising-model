# Sparse observation and Gaussian precision on the actual critical lattice

2026-10-07 UTC, batch 10. Author: root. **Status: adopted after independent non-author review and two corrections; see [review](review-sparse-observation-equivalence.md).**

This note proves a finite comparison between two complete microscopic linear prediction problems, followed by a fixed-degree polynomial comparison on the prescribed critical lattice. Neither result requires a pure-power two-point premise or a plane scaling limit. The target remains the full Gaussian magnetic source with the actual block-variance normalization.

The inverse is taken separately for every observed mask. Its extra prediction energy is bounded by a weighted square sum of the original two-point function. On the previously established selected radii this error vanishes. A matching Gaussian precision experiment and sparse-reveal experiment then have the same asymptotic cubic score relative to their respective complete linear classes. The weak-strength coefficient is an actual mixed fourth cumulant, which controls the original magnetic fourth deficit. Its strict positivity remains unproved.

## 1. Source and scope

The following peer files were fetched and read in full at [034ce36d67131b45cf5e7a38ae7e2df74ee69a1e](https://github.com/TheorySwampland/ising-model/tree/034ce36d67131b45cf5e7a38ae7e2df74ee69a1e). The random-submatrix residual, diagonal normalization, ordered limits, and cubic score were independently recalculated.

| File | Git blob | Adopted interface |
| --- | --- | --- |
| [sparse-mask-complete-linear.md](https://github.com/TheorySwampland/ising-model/blob/034ce36d67131b45cf5e7a38ae7e2df74ee69a1e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/sparse-mask-complete-linear.md) | 55e1aebcdd1b824d8db30dbae972cb45411ad440 | SM1–SM31: finite projection, conditional mask variance, complete linear convergence under (P),(R), and conditional cubic consequence |
| [review-sparse-mask-complete-linear.md](https://github.com/TheorySwampland/ising-model/blob/034ce36d67131b45cf5e7a38ae7e2df74ee69a1e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-sparse-mask-complete-linear.md) | 160f08c5d8c3a1c97cb75cd745476ef62eb168e3 | Complete review, including the mask-dependent coefficient class and hidden nonlinear information boundary |
| [weak-noise-cubic-certificate.md](https://github.com/TheorySwampland/ising-model/blob/034ce36d67131b45cf5e7a38ae7e2df74ee69a1e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/weak-noise-cubic-certificate.md) | 4779a0518310cbf068a56e9203aa40bf1f074f86 | WN1–WN24, particularly the finite algebra WN11–WN20 |

SM closes the complete linear mask gap that [the batch-9 refresh](late-sparse-observation-refresh.md) correctly left open at its older source version. It assumes the actual bound and Riesz limit with \(1<p<2\). Here the deterministic trial is instead chosen by a finite covariance system, after which actual critical bounds apply. The new mask probability is \(t/(1+t)\), distinct from SM's exponential probability; it makes an exact finite match to Gaussian precision \(t\).

The same-batch [weak-noise-transfer.md](weak-noise-transfer.md) independently develops the Gaussian experiment, its conditional fixed-smooth-test limit, and the finite spectral normalization. Its author proposed the translation/Cauchy plane-window argument fully proved in Section 3. Earlier [Gaussian plateau](gaussian-plane-selection.md), [block normalization](variance-field.md), [Gaussian source comparison](late-heat-scale-refresh.md), and [finite observation](boundary-observation-clock.md) interfaces retain their recorded sources. No entire historical chain is newly audited.

The primary infrared bound was reopened in [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Section 5.3, especially (5.36)–(5.37), whose dimension assumption is \(d>2\). The arbitrary-field covariance comparison was reopened in [Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), Corollary 1.3. It is differentiated at zero field in Section 7; entrywise comparison at nonzero field is not promoted to a Loewner comparison.

## 2. A finite relative bound for the complete mask-dependent linear class

Work in a finite free zero-field nearest-neighbor Ising graph in \(\mathbb Z^3\), at coupling \(\beta_c\). Let \(I\) be a finite observed set and \(X\) a centered spin linear statistic, with arbitrary real coefficients. Write
\[
 G_{ij}=E[\sigma_i\sigma_j],\qquad F_i=E[X\sigma_i],\qquad
 \eta=\tfrac12\operatorname{sech}^2(6\beta_c)>0.
 \tag{SO1}
\]
Every principal submatrix satisfies \(G_B\succeq\eta I_B\). Condition outside the even checkerboard part of a coefficient support. The remaining spins are conditionally independent, with conditional variances at least \(\operatorname{sech}^2(6\beta_c)\). This bounds total variance by that constant times the even coefficient square sum. The odd conditioning gives the odd sum; adding proves the assertion. This concerns the original covariance before revealing spins.

Take independent masks \(B_i\sim\mathrm{Bernoulli}(\pi_i)\), independent of the spins. Omit sites with \(\pi_i=0\); allow \(0<\pi_i\le1\) on the remaining set, and put \(\Pi=\operatorname{diag}(\pi_i)\). For each realized mask,
\[
 L_B=F_B^{\mathsf T}G_B^{-1}\sigma_B,\qquad
 Q_B^{\rm av}=E_B[F_B^{\mathsf T}G_B^{-1}F_B].
 \tag{SO2}
\]
The empty mask contributes zero. Coefficients may be arbitrary functions of the full mask. An affine mask-only term has no benefit by spin-flip symmetry.

Let the deterministic vector \(u\) solve
\[
 [(I-\Pi)+G\Pi]u=F,\qquad q=F^{\mathsf T}\Pi u.
 \tag{SO3}
\]
The matrix is similar to \(K=I-\Pi+\Pi^{1/2}G\Pi^{1/2}\succeq\eta I\), so it is invertible. The deterministic-coefficient reveal predictor \(T_B=\sum_{i\in B}u_i\sigma_i\) satisfies
\[
 E[XT_B]=E[T_B^2]=q,\qquad
 q=\sum_i\pi_i(1-\pi_i)u_i^2+(\Pi u)^{\mathsf T}G(\Pi u).
 \tag{SO4}
\]
SO3 is its annealed normal equation. Thus \(0\le q\le EX^2\), and the first term on the right is at most \(q\).

For \(r_B=F_B-G_Bu_B\), conditional on \(B_i=1\), SO3 and \(G_{ii}=1\) give
\[
 r_i=\sum_{j\ne i}(\pi_j-B_j)G_{ij}u_j.
\]
The other masks remain independent. Consequently
\[
 E_B\|r_B\|^2
 =\sum_j\pi_j(1-\pi_j)u_j^2\sum_{i\ne j}\pi_iG_{ij}^2.
 \tag{SO5}
\]
Completion of the square separately for each mask gives
\[
 Q_B^{\rm av}-q=E|L_B-T_B|^2
              =E_B[r_B^{\mathsf T}G_B^{-1}r_B].
 \tag{SO6}
\]
Define
\[
 \beta_I=\max_{j\in I}\sum_{i\in I\setminus\{j\}}\pi_iG_{ij}^2.
\]
The exact residual and finite covariance coercivity prove
\[
 \boxed{
 0\le Q_B^{\rm av}-q
 \le\eta^{-1}\beta_I\sum_j\pi_j(1-\pi_j)u_j^2
 \le\eta^{-1}\beta_I q.}
 \tag{SO7}
\]
No random inverse was replaced by an averaged inverse. The first bound also vanishes for deterministic masks.

On the same spin space independently observe
\[
 U_i=\sigma_i+\sqrt{(1-\pi_i)/\pi_i}\,\xi_i,\qquad
 \xi_i\stackrel{\rm iid}{\sim}N(0,1).
 \tag{SO8}
\]
Its complete linear energy is exactly
\[
 F^{\mathsf T}[G+\operatorname{diag}((1-\pi_i)/\pi_i)]^{-1}F=q;
 \tag{SO9}
\]
the coefficient vector is \(\Pi u\). Thus SO7 compares two fully optimized microscopic linear spaces. It does not identify their full nonlinear posteriors.

The rational calibration [sparse_observation_equivalence.py](../check/sparse_observation_equivalence.py) checks SO3–SO9 on finite spin laws, all masks, signed and positive sources, and probabilities including zero and one. It tests finite algebra, not critical positivity.

## 3. A plane norm from the actual covariance

From here \(G(x)=E_{\mu_{\beta_c}^{\rm f}}[\sigma_0\sigma_x]\) is the prescribed infinite free-state covariance. Fix nonzero nonnegative \(\rho\in C_c^\infty(\mathbb R^2)\). For every sufficiently large real \(N\ge N_0(\rho)\ge2\), so that the positive patch meets the lattice, put \(\rho_i=\rho(i/N)\), \(I_N=\{i:\rho_i>0\}\), and
\[
 \lambda_N=\lambda_{\max}
 \bigl((\sqrt{\rho_i}\,G((0,i-j))\sqrt{\rho_j})_{i,j\in I_N}\bigr),
 \qquad b_N=(N^2\lambda_N)^{-1/2}.
 \tag{SO10}
\]
These are deterministic quantities of the original model. For all sufficiently large \(N\), a diagonal test inside a positive patch gives \(\lambda_N\ge c_\rho>0\). With \(R=\lfloor N\rfloor\) and \(\chi_R=\sum_{|x|_\infty\le R}G(x)\),
\[
 \boxed{
 c_\rho\frac{\chi_R}{N}\le\lambda_N\le C_\rho N,\qquad
 \sup_{i\in\mathbb Z^2}\sum_{j\in I_N}\rho_jG((0,i-j))
 \le C_\rho\lambda_N.}
 \tag{SO11}
\]

Here is a proof requiring only translation, Cauchy–Schwarz, positivity, and the infrared bound. Choose a square \(B\subset I_N\) of side \(L\asymp_\rho N\) with \(\rho_i\ge\rho_0>0\), and set \(Y=\sum_{i\in B}\sigma_{(0,i)}\). A Rayleigh test with vector \(1_B/\sqrt\rho\) gives
\[
 \operatorname{Var}Y/|B|\le\lambda_N/\rho_0.
 \tag{SO12}
\]
For any translation \((t,u)\), \(0\le E[Y\,\tau_{(t,u)}Y]\le\operatorname{Var}Y\). The overlap of two square indicators is at least \(c|B|\) on a centered square of side \(L/2\). Therefore
\[
 \sum_{r\in[-L/4,L/4]^2\cap\mathbb Z^2}G((t,u+r))
 \le C\,\operatorname{Var}Y/|B|\le C_\rho\lambda_N.
 \tag{SO13}
\]
A bounded number of translated squares of this size covers the fixed rescaled observation support, whatever the external index \(i\). This proves the plane row bound. The same covering at each of the \(2R+1\) normal coordinates gives \(\chi_R\le C_\rho N\lambda_N\). Finally \(G(x)\le C/(1+|x|)\) makes every plane row in a fixed \(O(N)\) support at most \(CN\); the symmetric Schur bound yields \(\lambda_N\le C_\rho N\). No translation or reflection property is attributed to a punctured graph.

Use
\[
 \mathscr H_N=\ell^2(I_N,N^{-2}\rho),\qquad
 T_{N,H}(g)=b_N\sum_{i\in I_N}\rho_i g_i\sigma_{(0,i)},
 \tag{SO14}
\]
where \(H\) is any finite free outer box containing the observation set. Its covariance operator is
\[
 (C_{N,H}g)_i=\lambda_N^{-1}
          \sum_{j\in I_N}\rho_jG_H((0,i),(0,j))g_j.
 \tag{SO15}
\]
It is positive self-adjoint on \(\mathscr H_N\), and \(0\preceq C_{N,H}\preceq I\). The infinite operator has norm one. Entrywise GKS domination bounds the finite quadratic form at \(g\) by the infinite form at \(|g|\), which is at most \(\|g\|^2\). This absolute-envelope argument is essential; entrywise GKS alone is not a Loewner comparison. SO11 also gives \(\|C_{N,H}g\|_\infty\le C_\rho\|g\|_\infty\).

## 4. The original magnetic source and bounded microscopic tests

Keep
\[
 w_N(x)=e^{-|x|^2/(2N^2)},\qquad
 \Gamma_R^2=\operatorname{Var}_\infty
       \Big(\sum_{x\in\{0,\ldots,R-1\}^3}\sigma_x\Big),\qquad
 X_{N,H}=\Gamma_R^{-1}\sum_{x\in H}w_N(x)\sigma_x .
 \tag{SO16}
\]
The retained all-scale comparisons are
\[
 \Gamma_R^2\asymp R^3\chi_R,\qquad E_HX_{N,H}^2\le C,\qquad
 E_H[X_{N,H}\sigma_{(0,i)}]\le C_\rho\chi_R/\Gamma_R
 \quad(i\in I_N).
 \tag{SO17}
\]
They follow from block tiling, positivity and the full Gaussian bounds recorded in Section 1. Finite covariances are dominated by the infinite ones, while the normalization remains fixed. In infinite volume \(E X_N^2\asymp1\). At fixed \(N\), Gaussian coefficient tails and the valid positive pairing envelope justify outer-volume convergence of every fixed moment.

Write \(F_i=E_H[X_{N,H}\sigma_{(0,i)}]\), and
\[
 v_{N,H}(i)=N^2b_NF_i=\frac{N}{\sqrt{\lambda_N}}F_i .
 \tag{SO18}
\]
Then \(E_H[X_{N,H}T_{N,H}(g)]=\langle v_{N,H},g\rangle\). Cauchy–Schwarz and \(C_{N,H}\preceq I\) give \(\|v_{N,H}\|\le\sqrt{E_HX_{N,H}^2}\le C\). SO11 and SO17 further imply
\[
 0\le v_{N,H}(i)\le C_\rho,\qquad
 0\le (C_{N,H}v_{N,H})(i)\le C_\rho.
 \tag{SO19}
\]
For the first bound, \(N(\chi_R/\Gamma_R)/\sqrt{\lambda_N}\le C\); the second uses the row bound.

Fix a smooth bounded \(h\ge0\) with \(\rho h\not\equiv0\). The list
\[
 g_0=v_{N,H},\qquad g_1=C_{N,H}v_{N,H},\qquad
 g_2=(h(i/N))_{i\in I_N}
 \tag{SO20}
\]
has uniformly bounded sup norms and \(\mathscr H_N\) norms. Positive pairing and Hölder bound all fixed joint moments of \(X_{N,H}\) and \(T_{N,H}(g_j)\). General signed bounded test lists can use absolute coefficient envelopes.

The first two profiles depend on \(N,H\) and the actual covariance. They are deterministic before observing spins or masks. This theorem does not call them three fixed smooth continuum tests. The conditional fixed-smooth-test result in the companion note is separate.

## 5. Exact noise covariance and fixed polynomial comparison

Fix \(\alpha>0\), held constant during spatial limits, and set
\[
 t_i=\alpha\rho_i/\lambda_N,\qquad \pi_i=t_i/(1+t_i).
 \tag{SO21}
\]
In the Gaussian experiment observe \(U_i=\sigma_i+t_i^{-1/2}\xi_i\), equivalently the primitive \(t_i\sigma_i+\sqrt{t_i}\xi_i\). The posterior adds only single-site fields: its quadratic likelihood term is constant since \(\sigma_i^2=1\). All original couplings remain.

In the reveal experiment keep the full record \((B,\sigma_B)\). On the respective spaces set
\[
 Z^G_{N,H}(g)=b_N\sum_i\rho_i g_iU_i,\qquad
 Z^B_{N,H}(g)=b_N\sum_i\rho_i g_i B_i\sigma_i/\pi_i.
 \tag{SO22}
\]
Conditionally on the original spins, both have mean \(T_{N,H}(g)\), and exactly the same deterministic covariance:
\[
 \operatorname{Cov}(Z^E(g),Z^E(k)\mid\sigma)
 =\alpha^{-1}\langle g,k\rangle_{\mathscr H_N},
 \qquad E\in\{B,G\}.
 \tag{SO23}
\]
For the mask, this uses \((1-\pi_i)/\pi_i=1/t_i\) and \(\sigma_i^2=1\).

For clarity, the higher-moment estimate is also given. Set \(a_i=b_N\rho_i g_i\). The conditional \(k\)-th cumulant of the centered mask noise is
\[
 \sum_i a_i^k\sigma_i^k\,\kappa_k(B_i)/\pi_i^k.
\]
For \(k\ge2\), the Bernoulli cumulant polynomial vanishes at both zero and one and obeys \(|\kappa_k(B_i)|\le C_k\pi_i(1-\pi_i)\). Put
\[
 J_N(g)=\max_i|a_i|/\pi_i
       =\max_i b_N(\lambda_N/\alpha+\rho_i)|g_i|.
\]
The cumulant is consequently bounded in absolute value by
\[
 C_k J_N(g)^{k-2}\alpha^{-1}\|g\|_{\mathscr H_N}^2.
 \tag{SO24}
\]
SO11 and the uniform sup bound give \(J_N(g)\le C_\alpha N^{-1/2}\). Mixed cumulants for a fixed list obey the analogous bound, by taking the maximum jump and a Cauchy–Schwarz covariance envelope. Conditional Gaussian cumulants of order at least three vanish.

Moment-partition formulas and the bounded moments of the common conditional means now show: for any polynomial \(P_N\) of fixed degree in a fixed finite test list, with deterministic coefficients uniformly bounded in \(N,H\),
\[
 \begin{split}
 &|E_H P_N(Z^B)-E_H P_N(Z^G)|\\
 &\quad+|E_H[X_{N,H}P_N(Z^B)]-E_H[X_{N,H}P_N(Z^G)]|
 \le C_{\alpha,P}N^{-1/2}.
 \end{split}
 \tag{SO25}
\]
The same polynomial coefficients are used in both spaces, and the same statement applies to \(P_N^2\). In the mixed term, first condition on all spins; the noise-moment difference is bounded by a polynomial in the common means, after which Hölder applies. Constants may depend on the fixed degree, coefficient bound and strength. Neither degree nor coefficient bound may grow. This is finite moment comparison, not total variation equivalence or identification of full posterior sigma fields.

## 6. The complete linear baseline and selected scales

The complete Gaussian linear energy is
\[
 q^G_{N,H}(\alpha)=
 \alpha\langle v_{N,H},(I+\alpha C_{N,H})^{-1}v_{N,H}\rangle .
 \tag{SO26}
\]
The finite Hilbert space contains every microscopic coordinate; this is the complete optimum. SO9 identifies it exactly with the deterministic-coefficient reveal optimum. Let \(Q^B_{N,H}\) be the complete mask-dependent optimum SO2. The infrared bound on the plane gives
\[
 \sup_j\sum_{i\in I_N\setminus\{j\}}
 G_H((0,i),(0,j))^2\le C_\rho\log(2+N).
\]
SO7, \(\pi_i\le\alpha\rho_i/\lambda_N\), and SO17 prove
\[
 \boxed{
 0\le Q^B_{N,H}-q^G_{N,H}
 \le C_\rho\alpha\,\frac{\log(2+N)}{\lambda_N}.}
 \tag{SO27}
\]
This is uniform over all finite free outer boxes containing the observations. The sharper relative form SO7 is still valid.

On the previously retained deterministic selected radii, \(\chi_R\ge cR^{3/2}\); SO11 gives \(\lambda_N\ge c_\rho N^{1/2}\) when \(R=\lfloor N\rfloor\) is selected. Thus SO27 is \(O_\alpha(N^{-1/2}\log N)\). More generally it needs only \(\lambda_N/\log N\to\infty\) on the scales being used. That condition has not been proved here on all scales.

For a common polynomial from SO25, let its gain over each complete linear class be
\[
 \mathfrak G^B=2E_H[X_{N,H}P_N(Z^B)]-E_HP_N(Z^B)^2-Q^B_{N,H},
\]
and define \(\mathfrak G^G\) with \(G,q^G\). Then
\[
 \boxed{
 |\mathfrak G^B-\mathfrak G^G|
 \le C_{\alpha,P}\left[N^{-1/2}+\frac{\log(2+N)}{\lambda_N}\right].}
 \tag{SO28}
\]
On each experiment's own finite probability space, with its true posterior \(M\) and complete linear optimizer \(L\), this gain equals exactly
\[
 E_H|M-L|^2-E_H|M-P|^2.
\]
Neither full-posterior convergence nor separate convergence of these two errors is assumed.

## 7. Cubic score and the original magnetic fourth deficit

Abbreviate \(C=C_{N,H}\), \(v=v_{N,H}\), \(Y=T_{N,H}(h)\),
\(n_N=\|h\|_{\mathscr H_N}^2\to n=\int\rho h^2>0\), and \(\nu=E_HY^2\le n_N\). In the Gaussian experiment set
\[
 \widetilde L=\alpha Z^G(v)-\alpha^2Z^G(Cv),\qquad
 \mathcal C=(Z^G(h))^3-3(\nu+n_N/\alpha)Z^G(h),\qquad S=E_H\mathcal C^2 .
 \tag{SO29}
\]
The finite WN algebra gives, with \(r=n_N/\alpha\),
\[
 S=6r^3+18\nu r^2+9(E_HY^4-\nu^2)r
        +(E_HY^6-6\nu E_HY^4+9\nu^3),
 \tag{SO30}
\]
\[
 B=\kappa_4(X_{N,H},Y,Y,Y)
 -\alpha\kappa_4(T(v),Y,Y,Y)+\alpha^2\kappa_4(T(Cv),Y,Y,Y)
 =E_H[(X_{N,H}-\widetilde L)\mathcal C].
 \tag{SO31}
\]
Independent Gaussian fourth cumulants vanish. The cubic need not be orthogonal to the full linear space. Take \(P_N=\widetilde L+(B/S)\mathcal C\), using identical coefficients in the mask experiment. They are uniformly bounded at fixed \(\alpha\), since \(S\ge6n_N^3\alpha^{-3}\) and all signal moments are bounded. Its exact Gaussian gain is
\[
 \mathfrak G^G_{N,H}
 =B^2/S-\alpha^5\langle C^2v,(I+\alpha C)^{-1}C^2v\rangle .
 \tag{SO32}
\]
Let \(A_{N,H}=-\kappa_4(X_{N,H},Y,Y,Y)\ge0\). Uniform finite moments and \(0\preceq C\preceq I\) imply, for \(0<\alpha\le1\),
\[
 \left|\alpha^{-3}\mathfrak G^G_{N,H}
       -A_{N,H}^2/(6n_N^3)\right|\le C_{\rho,h}\alpha .
 \tag{SO33}
\]
With SO28 this gives the actual reveal version
\[
 \boxed{
 \left|\alpha^{-3}\mathfrak G^B_{N,H}-\frac{A_{N,H}^2}{6n_N^3}\right|
 \le C_{\rho,h}\alpha+C_{\alpha,\rho,h}
       \left[N^{-1/2}+\frac{\log(2+N)}{\lambda_N}\right].}
 \tag{SO34}
\]
The order is outer box first, selected real spatial scales at fixed strength second, and \(\alpha\downarrow0\) last. The \(C_\alpha\) here does not certify a simultaneous strength/mesh limit.

The coefficient has direct magnetic meaning without identifying a plane trace law. For a positive finite spin source \(w\), put \(D(w)=-\kappa_4(M_w)\). DSS Corollary 1.3, twice differentiated in any real field direction \(u\) at zero, gives
\(-\kappa_4(\sigma_i,\sigma_j,M_u,M_u)\ge0\).
Thus \(D\) has nonnegative Hessian on the positive source cone. Fourth-degree homogeneity and convexity make \(D^{1/4}\) subadditive there: rescale two sources into the convex sublevel set \(D\le1\). Differentiating its triangle inequality along \(Y+tX\), for positive spin linear statistics \(X,Y\), proves
\[
 0\le-\kappa_4(X,Y,Y,Y)\le D(X)^{1/4}D(Y)^{3/4}.
 \tag{SO35}
\]
Zero cases follow by continuity. Since \(D(Y)=3(EY^2)^2-EY^4\le2(EY^2)^2\le2n_N^2\),
\[
 \boxed{
 D(X_{N,H})\ge\frac{A_{N,H}^4}{8n_N^6},\qquad
 \delta_{N,H}:=\frac{D(X_{N,H})}{2(E_HX_{N,H}^2)^2}
 \ge c_{\rho,h}A_{N,H}^4.}
 \tag{SO36}
\]
The normalization cancels from \(\delta_{N,H}\), so its outer limit is the original full-Gaussian fourth deficit of AT/PB. The companion independently proves SO35 and its current interpretation. A positive lower limit of \(A\) would force a positive magnetic fourth amplitude without a Riesz premise. No such lower limit is supplied.

The weak-strength order matters. A positive total microscopic nonlinear residual, or a fixed-strength score whose higher-order terms are not controlled, is not used as a reverse criterion. SO33–SO36 isolate the \(\alpha^3\) coefficient and compare it to the magnetic deficit. Fixed pure-power normalization, all-scale uniqueness, positivity of this coefficient, and special conformal covariance remain open.

## 8. Dimension audit and retained failure

SM uses \(\sum_{\mathbb Z^2}G^2<\infty\), available at \(p>1\), as a sufficient condition. Its finite-support fluctuation calculation admits a wider elementary bound. If a plane covariance obeys \(G(r)\le C(1+|r|)^{-p}\), the fluctuation budget at reveal size \(O(a^{2-p})\) satisfies
\[
 a^{2-p}\sum_{|r|\le C/a}G(r)^2
 \le C\begin{cases}
 a^p,&0<p<1,\\
 a\log(2/a),&p=1,\\
 a^{2-p},&1<p<2.
 \end{cases}
 \tag{SO37}
\]
Every bound vanishes, while the mean quadrature still needs \(p<2\). Thus the finite linear argument can also handle \(p=1\) if the matching conditional two-point limit is assumed separately. This neither proves that limit nor excludes a Gaussian endpoint of the original magnetic problem. It is a dimension-dependent counting bound, not planar topology transferred to three dimensions.

The failed shortcut would invert an averaged observed covariance and then declare the complete nonlinear posterior identified. SO5–SO7 account for the missing inverse cost; SO25 controls only a fixed collection of polynomial moments. These boundaries are retained for continuation.
