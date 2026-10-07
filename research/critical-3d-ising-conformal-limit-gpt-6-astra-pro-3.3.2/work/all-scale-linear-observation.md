# All-scale linear observation and a simultaneous weak-strength cubic comparison

Research batch 21, 2026-10-07. Unit: Ising 3.3.2. Source boundary: 18cfbfb38e5737cf6ed73278376a59634ab1a7a2.

The original critical model already supplies enough susceptibility growth to remove the selected-scale restriction from the recent sparse-mask/Gaussian complete linear comparison. For the unchanged full Gaussian magnetic source, this note also retains the strength dependence of the particular three-test cubic predictor. The resulting error tends to zero when observation strength and lattice scale vary together, on every sufficiently large real scale, with an integrable logarithmic-scale error.

These are actual comparison estimates. They do not prove a positive mixed fourth amplitude, a positive limiting Binder defect, convergence of complete nonlinear posteriors, or the original conformal scaling limit. The final heat implication retains that missing amplitude explicitly.

## 1. Sources, scope and the original magnetic normalization

The following primary repository proofs were read in full and independently reconstructed at the fixed source boundary. The two original susceptibility blobs are unchanged from this unit's previous full adoption.

| Source | Git blob | Use |
|---|---|---|
| 3.3.4/work/sparse-observation-equivalence.md | ce911f807040958e116d17113ce1d529c4325006 | SO1–SO37: exact random inverse, matched precision, plane spectral norm, original Gaussian source and cubic score |
| 3.3.4/work/weak-noise-transfer.md | 68cc84dfc6564ef627f0888c349b2477e87d688b | WT1–WT34: complete Gaussian linear class, exact cubic algebra and mixed-to-pure defect |
| original unit/work/susceptibility-bound.md | 4e52753101323f8d104c95965d2e9829aebdff97 | Actual all-scale cube susceptibility lower bound |
| original unit/work/susceptibility-growth-refinement.md | 291f4e8547cb2201c2b0be9a8de993ea032d4d8b | Strict all-scale refinement; no rate is assigned to its divergent factor |
| 3.3.3/work/gaussian-heat-scale-bridge.md | e6ef035f99f0058436c54cf3563d6a8c9a8a991e | GHSC1–GHSC33: exact original-source heat/defect comparison, used only in §8 |
| 3.3.4/work/gaussian-linear-heat.md | 69d3fdd2268db928b815f1b003e0f630e01c5d3d | Full Gaussian source matrix and localized linear heat estimate, used only in §8 |

The general finite mask comparison, finite Gaussian cubic formula, spectral normalization and mixed-defect inequality retain their peer attribution. The additions here are their all-scale consequence and the explicit strength-uniform Bernoulli calculation in §§5–7. The relevant parts of the SO review were read after reconstruction; its pass label is not a premise. The conditional Riesz/trace branches of WT were read, but are not used. The complete intake and precise reading boundary are recorded in [batch21-heat-intake.md](../input/batch21-heat-intake.md).

Let \(G(x)=E_\infty[\sigma_0\sigma_x]\) be the prescribed critical free-state covariance on \(\mathbb Z^3\), and define
\[
\chi_R=\sum_{|x|_\infty\le R}G(x).
\]
The retained actual inputs are
\[
G(x)\le \frac{C}{1+|x|},\qquad
cR^{4/3}\le\chi_R\le CR^2,\qquad
\frac{\chi_R}{R^{4/3}}\longrightarrow\infty .
\tag{AL1}
\]
The susceptibility is a sum of the infinite-state covariance, not a finite-box susceptibility. For real radii its definition uses the same lattice cube, hence \(\chi_R=\chi_{\lfloor R\rfloor}\). The lower bound and strict refinement therefore hold on all real scales as well.

For every real \(N\ge1\), keep the original source and its original infinite-state variance:
\[
w_N(x)=e^{-|x|^2/(2N^2)},\quad
M_N=\sum_xw_N(x)\sigma_x,\quad
V_N=E_\infty M_N^2,\quad X_N=M_N/\sqrt{V_N}.
\tag{AL2}
\]
In a finite free outer box \(\Lambda\), use
\[
X_{N,\Lambda}=V_N^{-1/2}\sum_{x\in\Lambda}w_N(x)\sigma_x.
\]
The denominator remains \(V_N\), so \(E_\Lambda X_{N,\Lambda}^2\le1\). At fixed \(N\), \(\ell^1\) Gaussian tails and free-volume moment convergence give \(X_N\) and all fixed moments. No renormalization is performed at an intermediate cutoff.

## 2. Actual plane calibration at every large real scale

Fix nonzero nonnegative \(\rho\in C_c^\infty(\mathbb R^2)\), and a bounded nonnegative smooth \(h\) with \(\rho h\not\equiv0\). Put \(\rho_i=\rho(i/N)\), \(I_N=\{i:\rho_i>0\}\). Only \(N\ge N_0(\rho,h)\) is used, so the positive patches contain lattice points and all norms below are nonzero.

The deterministic spectral normalization is
\[
\lambda_N=\lambda_{\max}
\left(\sqrt{\rho_i}\,G((0,i-j))\sqrt{\rho_j}\right)_{i,j\in I_N},
\qquad b_N=(N^2\lambda_N)^{-1/2}.
\tag{AL3}
\]
The peer's translation/Cauchy proof gives, with \(R=\lfloor N\rfloor\),
\[
c_\rho\frac{\chi_R}{N}\le\lambda_N\le C_\rho N,\qquad
\sup_{i\in\mathbb Z^2}\sum_{j\in I_N}\rho_jG((0,i-j))
\le C_\rho\lambda_N.
\tag{AL4}
\]
Here is the part that fixes the susceptibility's identity. Choose a square \(B\subset I_N\) of side comparable to \(N\), where \(\rho_i\ge\rho_0>0\), and set \(Y_B=\sum_{i\in B}\sigma_{(0,i)}\). A Rayleigh test bounds \(\operatorname{Var}Y_B/|B|\) by \(\lambda_N/\rho_0\). For every normal and tangential translation, covariance Cauchy–Schwarz bounds \(E[Y_B\,\tau Y_B]\) by \(\operatorname{Var}Y_B\). Its positive overlap sum bounds the covariance mass of each translated planar square of side comparable to \(N\) by \(C_\rho\lambda_N\). Cover a radius-\(R\) cube at each of its \(2R+1\) normal heights. This yields precisely \(\chi_R\le C_\rho N\lambda_N\). The infrared bound on a two-dimensional patch gives the upper bound in AL4. Neither a selected radius nor a Riesz limit is used.

Set
\[
\varepsilon_N=\frac{\log(2+N)}{\lambda_N},\qquad
d_N=\frac{\lambda_N}{N^2}.
\]
Combining AL1 and AL4 gives the actual all-scale bounds
\[
\lambda_N/N^{1/3}\longrightarrow\infty,\qquad
\varepsilon_N=o\!\left(N^{-1/3}\log(2+N)\right),\qquad
0<d_N\le C_\rho N^{-1}.
\tag{AL5}
\]
In particular \(\lambda_N/\log N\to\infty\) on the full tail. This is the additional established input that removes SO's selected-scale restriction. The weaker \(cN^{4/3}\) part of AL1 suffices for every big-O rate below.

Use the finite Hilbert space
\[
\langle g,k\rangle_N=N^{-2}\sum_{i\in I_N}\rho_i g_i k_i,\qquad
T(g)=b_N\sum_{i\in I_N}\rho_i g_i\sigma_{(0,i)}.
\]
For a free box \(\Lambda\) containing \(I_N\), define
\[
(Cg)_i=\lambda_N^{-1}\sum_{j\in I_N}\rho_jG_\Lambda((0,i),(0,j))g_j,
\qquad
v_i=\frac{N}{\sqrt{\lambda_N}}E_\Lambda[X_{N,\Lambda}\sigma_{(0,i)}].
\tag{AL6}
\]
Then \(C\) is positive self-adjoint, \(0\preceq C\preceq I\), and
\[
\|v\|_N\le1,\qquad
\|v\|_\infty+\|Cv\|_\infty\le C_\rho,\qquad
n_N:=\|h\|_N^2\longrightarrow \int\rho h^2=:n>0.
\tag{AL7}
\]
For the contraction, bound the finite quadratic form at a signed \(g\) by the infinite quadratic form at \(|g|\), using entrywise GKS only inside this envelope. Its norm is one by AL3. Covariance Cauchy–Schwarz gives \(\|v\|_N\le1\). The retained full Gaussian estimates give \(V_N\asymp N^3\chi_R\) and \(E_\Lambda[X_{N,\Lambda}\sigma_{(0,i)}]\le C\chi_R/\sqrt{V_N}\). Combined with AL4, these prove the supremum bound for \(v\); the row bound proves it for \(Cv\). Thus \(v,Cv,h\) are three uniformly bounded deterministic arrays. They may depend on \(N,\Lambda\); they are not declared fixed continuum tests.

For every fixed moment order, \(T(g)\) has uniformly bounded moments whenever \(g\) is uniformly bounded. Expand any even moment and take absolute values of its coefficients; nonnegative spin correlations bound it by the corresponding even moment of \(T(|g|)\). This is a moment comparison, not a pointwise inequality between the random variables. The variance of the positive coefficient envelope is at most \(\|g\|_\infty^2\|1\|_N^2\), so the valid spin pairing bound applies. Hölder then covers all lower and joint absolute moments, including those with \(X_{N,\Lambda}\). No spectator-cumulant inequality is used.

## 3. Matched experiments and the full mask-dependent linear optimum

For \(0<\alpha\le1\), let
\[
t_i=\alpha\rho_i/\lambda_N,\qquad
\pi_i=\frac{t_i}{1+t_i}.
\tag{AL8}
\]
In the Gaussian experiment independently observe \(U_i=\sigma_i+t_i^{-1/2}\xi_i\). In the reveal experiment take independent \(B_i\sim\mathrm{Bernoulli}(\pi_i)\), independent of all spins, and keep the whole record \((B,\sigma_B)\). Define
\[
Z^G(g)=b_N\sum_i\rho_i g_i U_i,\qquad
Z^B(g)=b_N\sum_i\rho_i g_i B_i\sigma_i/\pi_i.
\tag{AL9}
\]
Conditional on all spins, the two records have the same mean \(T(g)\) and exactly the same covariance \(\alpha^{-1}\langle g,k\rangle_N\). The Gaussian primitive likelihood adds only single-site fields to the original Ising law because \(\sigma_i^2=1\). No equality of the complete posterior sigma fields is asserted.

The complete Gaussian linear energy is
\[
q^G=\alpha\langle v,(I+\alpha C)^{-1}v\rangle_N\le\alpha.
\tag{AL10}
\]
For each realized mask, let \(G_B\) be its actual spin covariance and \(F_B=(E_\Lambda X_{N,\Lambda}\sigma_i)_{i\in B}\). The full mask-dependent linear energy is
\[
Q^B=E_B[F_B^{\mathsf T}G_B^{-1}F_B].
\]
Every finite observed principal matrix obeys \(G_B\succeq\eta I\), where \(\eta=\tfrac12\operatorname{sech}^2(6\beta_c)>0\). Condition on one checkerboard complement and then the other: conditional independence and finite energy give the two coefficient square sums, and adding the two inequalities gives this constant.

For completeness, retain the exact finite random-inverse calculation. Let \(\Pi=\operatorname{diag}(\pi_i)\), solve \((I-\Pi+G\Pi)u=F\), and put \(q=F^{\mathsf T}\Pi u\). The matrix is similar to \(I-\Pi+\Pi^{1/2}G\Pi^{1/2}\succeq\eta I\). The trial \(\sum_{i\in B}u_i\sigma_i\) has annealed linear score \(q=q^G\). Conditional on \(B_i=1\), its residual is
\[
r_i=\sum_{j\ne i}(\pi_j-B_j)G_{ij}u_j.
\]
Independence of the other masks and completion of the square, separately for every mask, give
\[
Q^B-q^G=E_B[r_B^{\mathsf T}G_B^{-1}r_B]
\le\eta^{-1}\beta_I q^G,\qquad
\beta_I=\max_j\sum_{i\ne j}\pi_iG_{ij}^2 .
\tag{AL11}
\]
This is the credited SO7 inequality; no averaged matrix is substituted for the random inverse.

The plane infrared square sum is \(O(\log(2+N))\). Retaining the smaller bound \(q^G\le\alpha\) in AL10 now yields
\[
\boxed{0\le Q^B-q^G\le C_\rho\alpha^2\varepsilon_N}
\tag{AL12}
\]
uniformly over every sufficiently large real \(N\), every admissible finite free \(\Lambda\), and every \(0<\alpha\le1\). At fixed strength the error is \(o_\alpha(N^{-1/3}\log N)\), and it is integrable against \(dN/N\). This is an actual comparison of the two complete linear classes, including arbitrary mask-dependent coefficients.

## 4. The common cubic trial and its exact Gaussian score

Write \(X=X_{N,\Lambda}\), \(Y=T(h)\), \(\nu=E_\Lambda Y^2\), and \(n_N=\|h\|_N^2\). In either experiment define
\[
\widetilde L^E=\alpha Z^E(v)-\alpha^2Z^E(Cv),\qquad
\mathcal C^E=(Z^E(h))^3-3(\nu+n_N/\alpha)Z^E(h).
\]
The coefficient of the cubic is computed in the Gaussian experiment:
\[
B_\alpha=\kappa_4(X,Y,Y,Y)
-\alpha\kappa_4(T(v),Y,Y,Y)
+\alpha^2\kappa_4(T(Cv),Y,Y,Y),
\]
\[
S_\alpha=E(\mathcal C^G)^2,\qquad
k_\alpha=B_\alpha/S_\alpha,\qquad
P^E=\widetilde L^E+k_\alpha\mathcal C^E.
\tag{AL13}
\]
Use exactly the same deterministic arrays and coefficients in both experiments. Define their gains over their respective complete linear classes by
\[
\mathfrak G^E=2E_\Lambda[XP^E]-E_\Lambda[(P^E)^2]-Q^E,
\qquad Q^G=q^G,\quad Q^B\ \hbox{as above}.
\]
Let \(A_{N,\Lambda}=-\kappa_4(X,Y,Y,Y)\ge0\).

The credited exact Gaussian computation gives, with \(r=n_N/\alpha\),
\[
S_\alpha=6r^3+18\nu r^2
+9(EY^4-\nu^2)r
+EY^6-6\nu EY^4+9\nu^3,
\]
\[
\mathfrak G^G=\frac{B_\alpha^2}{S_\alpha}
-\alpha^5\langle C^2v,(I+\alpha C)^{-1}C^2v\rangle_N.
\tag{AL14}
\]
The four variance terms arise from Gaussian noise degrees three, two, one and zero, and are nonnegative. In particular \(S_\alpha\ge6n_N^3\alpha^{-3}\). Uniform moments, AL7, and \(n_N\ge n_*>0\) give
\[
|k_\alpha|\le C\alpha^3,\qquad
|B_\alpha+A_{N,\Lambda}|\le C\alpha,\qquad
\left|\alpha^{-3}\mathfrak G^G
       -\frac{A_{N,\Lambda}^2}{6n_N^3}\right|\le C\alpha.
\tag{AL15}
\]
All constants are uniform for \(0<\alpha\le1\), \(N\) and \(\Lambda\). The last estimate follows by writing \(\alpha^3S_\alpha=6n_N^3+O(\alpha)\); the linear loss divided by \(\alpha^3\) is at most \(\alpha^2\). Neither the cubic nor its normal ordering is assumed orthogonal to the true linear record space.

## 5. Strength-uniform mask cumulants

This step retains the spin factor in every odd conditional noise cumulant. It is stronger for this specific trial than applying the general fixed-strength maximum-jump estimate.

Set \(\zeta^E(g)=Z^E(g)-T(g)\). Write \(\Delta\) for a reveal expectation minus the Gaussian expectation at the same \(N,\Lambda,\alpha\). Conditional on all spins, both noises have zero mean and the same covariance. For \(k\ge2\),
\[
\frac{\kappa_k(B_i)}{\pi_i^k}
=t_i^{\,1-k}P_{k-2}(t_i).
\tag{AL16}
\]
For the orders needed here,
\[
\begin{array}{c|l}
k&P_{k-2}(t)\\ \hline
2&1\\
3&1-t\\
4&1-4t+t^2\\
5&1-11t+11t^2-t^3\\
6&1-26t+66t^2-26t^3+t^4 .
\end{array}
\]
These identities follow from \(\kappa_{k+1}=\pi(1-\pi)\partial_\pi\kappa_k\). Equivalently the polynomials obey
\[
P_{k-1}(t)=[1-(k-1)t]P_{k-2}(t)
+t(1+t)P'_{k-2}(t).
\]
Increase \(N_0\) so that \(\lambda_N\ge\|\rho\|_\infty\) and \(d_N\le1\). Then \(0<t_i\le1\) for all strengths under consideration, so these finitely many polynomials are uniformly bounded.

The independence of the mask bits means that a mixed conditional cumulant has only coincident site terms. With \(d_N=\lambda_N/N^2\), this gives the exact formulas
\[
\begin{split}
\kappa_{2\ell+1}\bigl(\zeta^B(g_1),\ldots,\zeta^B(g_{2\ell+1})\mid\sigma\bigr)
&=d_N^\ell\alpha^{-2\ell}\,
T\!\left(\prod_jg_j\,P_{2\ell-1}(t)\right),\\
\kappa_{2\ell}\bigl(\zeta^B(g_1),\ldots,\zeta^B(g_{2\ell})\mid\sigma\bigr)
&=d_N^{\ell-1}\alpha^{-(2\ell-1)}
N^{-2}\sum_i\rho_i\prod_jg_j(i)\,P_{2\ell-2}(t_i).
\end{split}
\tag{AL17}
\]
The first formula is used for orders three and five; the second for orders two, four and six. To check the scaling, each summand before simplification is \(b_N^k\rho_i^k\prod_jg_j(i)\,\sigma_i^k t_i^{1-k}P_{k-2}(t_i)\). For odd \(k\), the remaining \(\sigma_i\) is precisely the spin statistic \(T\) displayed above. It cannot be bounded by an unnormalized site count without losing this improvement.

The covariance-generated arrays and their fixed products are uniformly bounded. The moment bound following AL7 therefore gives, in any fixed spin \(L^q\) norm needed below,
\[
\|\kappa_3\|_q\le Cd_N\alpha^{-2},\quad
|\kappa_4|\le Cd_N\alpha^{-3},\quad
\|\kappa_5\|_q\le Cd_N^2\alpha^{-4},\quad
|\kappa_6|\le Cd_N^2\alpha^{-5}.
\tag{AL18}
\]
The even cumulants here are deterministic after conditioning because \(\sigma_i^{2\ell}=1\). Gaussian noise has no cumulants of these orders. AL18 uses the original spin moments for the odd orders, not an independence assumption about those spins.

We record explicitly the moment comparisons required for the cubic score. For any \(g\) among the bounded test list,
\[
|\Delta E[X(Z(h))^3]|\le Cd_N\alpha^{-2},\qquad
|\Delta E[Z(g)(Z(h))^3]|\le Cd_N\alpha^{-3}.
\tag{AL19}
\]
Indeed the first conditional difference is \(X\kappa_3(h,h,h)\). The second is
\[
T(g)\kappa_3(h,h,h)
+3T(h)\kappa_3(g,h,h)+\kappa_4(g,h,h,h).
\]
Hölder and AL18 prove AL19. In particular
\[
|\Delta E[Z(h)^4]|\le Cd_N\alpha^{-3}.
\]
For the sixth moment write \(m=T(h)\), \(r=n_N/\alpha\), and \(\kappa_j=\kappa_j(\zeta^B(h)\mid\sigma)\). The exact conditional difference from Gaussian noise is
\[
20m^3\kappa_3+15m^2\kappa_4+6m\kappa_5
+60mr\kappa_3+\kappa_6+15r\kappa_4+10\kappa_3^2.
\]
Consequently
\[
|\Delta E[Z(h)^6]|
\le C(d_N\alpha^{-4}+d_N^2\alpha^{-5}),\qquad
|\Delta E[(\mathcal C)^2]|
\le C(d_N\alpha^{-4}+d_N^2\alpha^{-5}).
\tag{AL20}
\]
For the second inequality expand \(\mathcal C^2=Z(h)^6-6(\nu+r)Z(h)^4+9(\nu+r)^2Z(h)^2\). The second moments agree exactly and \(\nu+r\le C/\alpha\). No term of the sixth-moment partition is omitted.

The linear-square and \(X\)-linear terms in the score agree exactly. Using AL19–AL20, \(|k_\alpha|\le C\alpha^3\), and the coefficients \(\alpha,-\alpha^2\) of \(\widetilde L\), gives
\[
\begin{split}
&\left|2E[XP^B]-E[(P^B)^2]
       -2E[XP^G]+E[(P^G)^2]\right|\\
&\quad\le
C\{\alpha^3d_N\alpha^{-2}
+\alpha^3(\alpha+\alpha^2)d_N\alpha^{-3}
+\alpha^6(d_N\alpha^{-4}+d_N^2\alpha^{-5})\}
\le C\alpha d_N.
\end{split}
\tag{AL21}
\]
The last step uses \(\alpha\le1\), \(d_N\le1\). This calculation explicitly retains the possible correlation of the noise's odd conditional cumulants with the signal.

## 6. All-scale simultaneous weak-strength comparison

Combine the polynomial score bound AL21 with the complete linear bound AL12:
\[
\boxed{|\mathfrak G^B-\mathfrak G^G|
\le C\bigl(\alpha d_N+\alpha^2\varepsilon_N\bigr).}
\tag{AL22}
\]
Together with AL15, this proves the main comparison:
\[
\boxed{\left|
\alpha^{-3}\mathfrak G^B_{N,\Lambda}
-\frac{A_{N,\Lambda}^2}{6n_N^3}
\right|
\le C\left(\alpha+\frac{\varepsilon_N}{\alpha}
                  +\frac{d_N}{\alpha^2}\right)}
\tag{AL23}
\]
for every sufficiently large real \(N\), every admissible free outer box, and every \(0<\alpha\le1\), with one constant independent of all three.

At fixed \(N,\alpha\), all objects have outer-volume limits. The source has an \(\ell^1\) tail, the observed set is finite, all covariance inverses have the fixed finite-energy lower bound, and there are finitely many masks. Every fixed moment through order six therefore passes, as do the complete linear energies and the displayed scores. Denote the resulting actual infinite-state quantities by \(A_N,\mathfrak G_N^E\). The same estimate AL23 holds for them. No infinite-plane posterior, infinite source-current construction or observation-field scaling law is needed.

One explicit schedule is
\[
\alpha_N=N^{-1/6}\sqrt{\log(2+N)}.
\tag{AL24}
\]
It belongs to \((0,1]\) for all sufficiently large \(N\). The constant lower bound in AL1, together with AL5, yields
\[
\boxed{\sup_\Lambda\left|
\alpha_N^{-3}\mathfrak G^B_{N,\Lambda}
-\frac{A_{N,\Lambda}^2}{6n_N^3}\right|
\le C N^{-1/6}\sqrt{\log(2+N)}\longrightarrow0.}
\tag{AL25}
\]
The supremum records uniformity of this finite-box comparison; it does not interchange an unidentified field-law limit with the volume limit. In particular AL25 also holds after the fixed-\(N\) outer limit, on the complete real-scale tail.

An optional covariance-adapted schedule is
\[
\alpha_N=\sqrt{\varepsilon_N}+d_N^{1/3}
\quad\hbox{once this is at most one}.
\]
Then AL23 is bounded by
\[
C(\sqrt{\varepsilon_N}+d_N^{1/3})
=o\!\left(N^{-1/6}\sqrt{\log(2+N)}\right).
\tag{AL26}
\]
The little-o uses the strict refinement in AL1; no unspecified rate for that refinement has been inserted. Both schedules are deterministic functions of the original covariance and scale, not choices based on the observed mask or spins.

The simultaneous passage proved here concerns the covariance-generated profiles \(v,Cv\), the actual finite normal-ordering constants and the same cubic trial in both experiments. It does not assert the same schedule for three fixed limiting smooth profiles under a separately assumed Riesz limit; their approximation rate could enter at order \(\alpha\), rather than order \(\alpha^3\).

## 7. Physical site budget and logarithmic-scale error

The observation experiment and its cost stay explicit. For every \(0<\alpha\le1\) and sufficiently large \(N\), \(t_i\le1\), so
\[
E|B|=\sum_i\frac{t_i}{1+t_i}
\asymp_\rho\sum_i t_i
\asymp_\rho \frac{\alpha N^2}{\lambda_N}
=\frac{\alpha}{d_N}.
\tag{AL27}
\]
The sum of Gaussian precisions is exactly \(\sum_i t_i\), hence comparable to this same site budget. Under AL24,
\[
c_\rho N^{5/6}\sqrt{\log(2+N)}
\le E|B|
\le C_\rho N^{3/2}\sqrt{\log(2+N)}.
\tag{AL28}
\]
The strict susceptibility refinement improves the last upper bound to little-o of its displayed order. The full geometric mask remains in the predictor, and optimization is performed separately for every mask.

For bounded \(g\), the largest centered reveal-noise coefficient is at most
\[
\max_i\frac{b_N\rho_i|g_i|}{\pi_i}
\le C\frac{\sqrt{d_N}}{\alpha_N}
\le C\frac{N^{-1/3}}{\sqrt{\log(2+N)}}\longrightarrow0
\tag{AL29}
\]
under AL24. This is compatible with the cumulant estimate, but is not used to identify complete high-dimensional record laws.

The deterministic right side of AL25 is integrable over logarithmic scale:
\[
\int_{N_0}^\infty
N^{-1/6}\sqrt{\log(2+N)}\,\frac{dN}{N}
\le C N_0^{-1/6}\sqrt{\log(2+N_0)}
\quad(N_0\ge2).
\tag{AL30}
\]
Thus, after the actual fixed-scale volume limit, the difference between the normalized reveal score \(\alpha_N^{-3}\mathfrak G_N^B\) and \(A_N^2/(6n_N^3)\) is absolutely integrable against \(dN/N\). These functions are measurable: on every compact interval of positive scales the observed sites embed in a fixed finite set, with zero-probability sites omitted by continuity; the source moments, finite covariance matrices and mask averages depend continuously on their deterministic parameters. No arbitrary subsequential selection is being integrated.

This is a scale-integrable calibration error for a particular nonlinear certificate. It is not the radial forcing itself and does not establish GS12 or the sign of the original lattice dissipation balance.

## 8. Meaning for the original Gaussian fourth defect and heat response

The credited positive-source quartic norm inequality gives
\[
A_{N,\Lambda}^4
\le[-\kappa_4(X_{N,\Lambda})]\,
   [-\kappa_4(Y)]^3,\qquad
-\kappa_4(Y)\le2n_N^2.
\]
It follows that
\[
\frac{-\kappa_4(X_{N,\Lambda})}{2}
\ge\frac94\left(\frac{A_{N,\Lambda}^2}{6n_N^3}\right)^2.
\tag{AL31}
\]
At finite volume the left side is half the raw fourth defect of the source normalized by the original \(V_N\); it is not silently called the Binder defect of that finite box. In the outer limit \(E_\infty X_N^2=1\), so it becomes the original \(\delta_N=-\kappa_4(X_N)/2\).

Let \(E_N=C N^{-1/6}\sqrt{\log(2+N)}\) be a valid AL25 error, and let \(h_N(t)\) be the exact observation heat quantity from the fixed GHSC geometry, with the unchanged Gaussian source. The already audited reverse comparison gives \(h_N(t)\ge c_*\delta_N\) for \(0<t\le1\). Therefore
\[
\boxed{
\delta_N\ge\frac94
 \bigl[\alpha_N^{-3}\mathfrak G_N^B-E_N\bigr]_+^2,\qquad
h_N(t)\ge\frac{9c_*}{4}
 \bigl[\alpha_N^{-3}\mathfrak G_N^B-E_N\bigr]_+^2.}
\tag{AL32}
\]
The final heat implication is a consequence of credited source-norm and heat comparisons, not a new proof of their mechanisms. It names an actual observation experiment with a complete linear baseline, deterministic simultaneous strength, original magnetic variance and an explicit vanishing, scale-integrable calibration error.

The new comparison does not prove that \(\alpha_N^{-3}\mathfrak G_N^B\), equivalently its mixed-fourth leading coefficient up to AL25, has positive liminf. A positive limiting score at a fixed uncontrolled strength cannot substitute for this coefficient. No complete nonlinear posterior convergence, hidden boundary-energy equality, retained-color HI43 estimate, fixed pure-power normalization, full-field uniqueness or special conformal covariance follows from the bounds above.

The all-scale linear equivalence and the simultaneous weak-strength error are unconditional actual-model conclusions. The strict non-Gaussian amplitude remains the separate mathematical target.
