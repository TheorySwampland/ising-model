# Natural plane channels, their trace experiment, and the missing hard-record energy

2026-10-08 UTC, batch 15. Author: boundary15. **Candidate for complete nonauthor review.** Only the prescribed three-dimensional, nearest-neighbor, zero-field critical free state is used in the lattice assertions. No previously frozen manuscript or other unit is changed.

The new conclusions are an operator-norm limit for the naturally normalized plane covariance, a common finite-test experiment obtained from the original Gaussian and rational-erasure records, a precise hard-to-trace energy excess controlling their common large-strength gap, and a genuine microscopic counterexample to exchanging the two limits. These statements do not prove that the excess vanishes for the required macroscopic targets.

The complete finite-energy comparison CS1–CS17 and complete HG1–HG20, with both complete independent reviews, were freshly read at commit [46affa8c776e616f28826c13a76d91343ebafb77](https://github.com/TheorySwampland/ising-model/commit/46affa8c776e616f28826c13a76d91343ebafb77). Their actual-background binary-regression comparison, not an asserted Blackwell equivalence, is credited below. The original-SQ trace and normalization input is this unit's [QT1–QT37](sq-plane-trace-and-profile-height.md) and [complete review](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-sq-plane-trace-and-profile-height.md). Source identities and actual read scopes are frozen separately.

## 1. The same state, scales, plane and source normalization

Keep QT's original SQ list and its actual Gaussian bulk normalization
\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad
\lambda_R=\sum_x w_R(x)G(x),\quad
V_R=E\Big(\sum_xw_R(x)\sigma_x\Big)^2,
\qquad
cR^{3/2}\le\lambda_R\le CR^2,\quad V_R\asymp R^3\lambda_R.
\tag{PC1}
\]
Here \(G(x)=E\sigma_0\sigma_x\), \(\Phi_R(f)=V_R^{-1/2}\sum_xf(x/R)\sigma_x\), and
\(T_R(g)=R V_R^{-1/2}\sum_zg(z/R)\sigma_{(0,z)}\).
All changes of \(R\) below use this existing list or an already chosen bulk-law subsequence of it. The plane is the actual lattice plane \(\{0\}\times\mathbb Z^2\).

We admit either of these deterministic observation profiles:

* a nonzero nonnegative \(\zeta\in C_c^\infty(\mathbb R^2)\);
* the full-plane Gaussian \(\zeta(z)=e^{-|z|^2/2}\).

Write \(\Omega=\{\zeta>0\}\), \(I_R=\{(0,z):\zeta(z/R)>0\}\), and define the actual covariance matrix and its norm by
\[
C_R^\zeta(z,w)=\sqrt{\zeta(z/R)}G((0,z-w))\sqrt{\zeta(w/R)},
\qquad \lambda_R^\zeta=\|C_R^\zeta\|_{\ell^2\to\ell^2}.
\tag{PC2}
\]
Zero rows may be included. In the Gaussian case this is a compact positive operator at every fixed \(R\): the square sum of its entries is at most \((\sum_z\zeta(z/R))^2<\infty\). Compact support gives a finite matrix.

The natural plane channels have
\[
q_{R,z}=\frac{\zeta(z/R)}{\lambda_R^\zeta},\qquad
s_{R,z}=\alpha q_{R,z},\qquad
\pi_{R,z}=\frac{s_{R,z}}{1+s_{R,z}},
\tag{PC3}
\]
and original records
\[
Y^G_{R,\alpha}=(\sqrt{s_{R,z}}\sigma_{(0,z)}+N_z)_{(0,z)\in I_R},
\quad
Y^E_{R,\alpha}=(B_z,B_z\sigma_{(0,z)})_{(0,z)\in I_R},
\quad
\mathcal H_R=\sigma(\sigma_i:i\in I_R).
\tag{PC4}
\]
The Gaussian noises and erasure flags are independent of the original spins, and independent across sites. All flags remain part of the erasure record. The Gaussian profile observes the complete plane; a compact profile observes its stated patch and is never renamed as the whole separating plane.

For any real square-integrable spin target \(F_R\), put
\[
P_H(R)=\|E[F_R\mid\mathcal H_R]\|_2^2,
\quad P_C(R,\alpha)=\|E[F_R\mid Y^C_{R,\alpha}]\|_2^2,
\quad \Delta_C(R,\alpha)=P_H(R)-P_C(R,\alpha),\quad C\in\{G,E\}.
\tag{PC5}
\]
The independent channel is a garbling of the same hard spins, so \(\Delta_C\ge0\). The nested fields used to prove this are \(\sigma(Y^C)\subset\sigma(Y^C,\mathcal H_R)\); the original hard field does not contain the Gaussian noises.

## 2. Natural calibration and a norm limit without another subsequence

**Theorem PC-A.** On the original SQ list, for either admitted profile,
\[
\lambda_R^\zeta\asymp_\zeta \lambda_R/R,\qquad
q_{R,*}:=\sup_zq_{R,z}\le C_\zeta R/\lambda_R\le C_\zeta R^{-1/2},
\qquad \sum_zq_{R,z}\asymp_\zeta R^3/\lambda_R<\infty.
\tag{PC6}
\]
For every already chosen subsequence on which \(\Phi_R\Rightarrow\Phi\), QT supplies the same joint trace \(T_R\Rightarrow T\) and continuous off-diagonal covariance representative \(K\). Define on \(L^2(\mathbb R^2)\)
\[
(A_\zeta f)(x)=\sqrt{\zeta(x)}\int K((0,x-y))\sqrt{\zeta(y)}f(y)\,dy.
\tag{PC7}
\]
This is a compact positive operator, and on that entire already chosen subsequence
\[
\boxed{\qquad
\tau_R:=\frac{R^4\lambda_R^\zeta}{V_R}\longrightarrow
\tau_\zeta:=\|A_\zeta\|\in(0,\infty).
\qquad}
\tag{PC8}
\]
Thus even the calibration factor needed for the limiting noisy plane experiment is fixed by this bulk law. It is not claimed to be independent of the bulk subsequence.

For compact \(\zeta\), the first assertion of PC6 is precisely QT30. For the Gaussian profile, let \(h_R(z)=\sqrt{\zeta(z/R)}\). The restricted covariance \(G((0,z))\) is positive definite on \(\mathbb Z^2\), and the lattice Gaussian \(h_R\) has nonnegative Fourier transform, by periodization of its ordinary Gaussian transform. Therefore \(G^{pl}*h_R\) is positive definite and has its maximum at zero. Its center value is at most \(C\lambda_R/R\): QT10 gives the near shell sum \(\lambda_RR^{-3/2}\sum_{n\le R}(n+1)^{-1/2}\), and the remaining Gaussian-weighted shells contribute at most \(C\lambda_R/R\). Consequently
\[
\sum_w C_R^\zeta(z,w)
\le C h_R(z)\lambda_R/R.
\tag{PC9}
\]
The Schur test proves the upper norm bound. A fixed square on which \(\zeta\) is bounded below, with QT's positive-patch Rayleigh argument, proves the lower bound. Since \(\sum_z\zeta(z/R)\asymp R^2\), the other assertions of PC6 follow. No new all-scale plane exponent is used.

Here are the operator convergence details. For lattice cells \(Q_{R,z}=(z+[0,1)^2)/R\), let \(U_R:\ell^2\to L^2\) be the isometry \((U_Ru)(x)=Ru_z\) on \(Q_{R,z}\). The positive finite-rank or compact operator
\[
A_R=\frac{R^4}{V_R}U_RC_R^\zeta U_R^*
\tag{PC10}
\]
has norm exactly \(\tau_R\), and step kernel
\(R^6V_R^{-1}\sqrt{\zeta(z/R)}G((0,z-w))\sqrt{\zeta(w/R)}\)
on \(Q_{R,z}\times Q_{R,w}\). QT's local uniform convergence of \(R^6G/V_R\) identifies its uniform limit away from the diagonal on every compact set as the kernel of PC7.

The diagonal must also be controlled in operator norm. For \(0<\epsilon\le1\), QT10 and the two-dimensional shell count give
\[
\sup_x\int_{|x-y|_\infty\le\epsilon}|A_R(x,y)|\,dy
\le C\frac{R^4}{V_R}\lambda_RR^{-3/2}(1+\epsilon R)^{1/2}
\le C(\epsilon+R^{-1})^{1/2}.
\tag{PC11}
\]
Changing \(\epsilon R\) by a fixed number of cells changes only the constant. Symmetry gives the same column estimate. The limit kernel has diagonal Schur mass at most \(C\epsilon^{1/2}\), since \(K((0,u))\le C|u|^{-3/2}\) near zero. The Schur test, first deleting a fixed diagonal neighborhood and then letting its width go to zero, proves \(A_R\to A_\zeta\) in operator norm for compact \(\zeta\). Truncated continuous kernels are compact, so the limit is compact as well.

For Gaussian \(\zeta\), PC9 and \(V_R\asymp R^3\lambda_R\) give the stronger row estimate
\(\int|A_R(x,y)|dy\le C\exp(-c|x|^2)\), with an adjusted constant for cells. The supremum of all rows and columns is bounded. Applying the two-sided Schur test to \(\mathbf1_{|x|>L}A_R\) gives an operator norm at most \(Ce^{-cL^2}\). The transpose has the same bound. Hence truncation of both coordinates to a fixed large box has uniformly vanishing operator error. The analogous limit estimate follows directly from QT26 and the Gaussian factors. Combining these tail bounds with the compact-box argument proves PC10 converges to PC7 also on the complete plane. QT32 gives a compactly supported nonnegative test of strictly positive trace variance, so \(A_\zeta\ne0\). This proves PC8, without selecting a new covariance or plane subsequence.

## 3. The finite-energy sandwich applies at the natural plane height

Let
\[
\nu=\operatorname{sech}^2(6\beta_c)>0,\qquad
k(s)=e^{-s/2}E\operatorname{sech}(\sqrt s\,N),\quad k(0)=1.
\tag{PC12}
\]
The previously proved CS comparison keeps the actual random conditional target half-jump in every hybrid background. If the current site's channel is excluded, its conditional spin variance is at least \(\nu\), even after arbitrary other-site channels and signed pins. The scalar Gaussian gain fraction is between \(\nu s/(1+\nu s)\) and \(1-k(s)\). This is the exact finite CS6–CS9 mechanism, which is not reattributed as a new inequality here.

Its application to PC3 yields
\[
\Delta_E(R,2\alpha)\le\Delta_G(R,\alpha)
\le\Delta_E(R,\nu\alpha)
\quad\hbox{if }\alpha q_{R,*}\le1/2;
\tag{PC13}
\]
the right inequality holds for every finite \(\alpha\ge0\). The complete-channel energy is monotone in strength, by Gaussian degradation or erasure thinning.

For the full Gaussian plane, the passage is kept in the original order. At each fixed \(R\), first use finite free outer boxes, finite spin targets and finitely many channel sites; then take the prescribed free-volume limit. Finite spin atoms and fixed channel kernels give joint total variation, hence bounded-target posterior-energy convergence. Extend to square-integrable targets by conditional-projection contraction, and finally exhaust the countable plane channel sites on the original common noises or flags. Conditional expectations converge in \(L^2\). PC6 gives a finite sum of erasure probabilities at fixed \(R,\alpha\); absence flags remain in the record, and the Gaussian noise sequence is a countable product, not an \(\ell^2\) random vector. The final hard field increases to exactly the whole plane in the Gaussian-profile case. These are the same valid CS countable-record steps with \(\sum q<\infty\), not a new infinite random-field construction.

**Theorem PC-B.** For any targets with \(\sup_R\operatorname{Var}F_R<\infty\), on the original SQ list or any pre-existing subsequence,
\[
\boxed{\quad
\mathcal D_G:=\lim_{M\to\infty}\limsup_R\sup_{\alpha\ge M}\Delta_G(R,\alpha)
=\lim_{M\to\infty}\limsup_R\sup_{\alpha\ge M}\Delta_E(R,\alpha)=:\mathcal D_E.
\quad}
\tag{PC14}
\]
Each inner supremum equals the value at \(M\). For every fixed \(M\), PC6 eventually makes \(Mq_{R,*}\le1/2\), so PC13 gives
\(d_E(2M)\le d_G(M)\le d_E(\nu M)\), where \(d_C(M)=\limsup_R\Delta_C(R,M)\). These decreasing bounded functions have limits, and fixed positive rescaling of \(M\) does not change them. This proves PC14.

The new application is to the actual profile of bulk height \(\Theta(R)\) and weighted mass \(\Theta(1)\). CS's abstract hypothesis is \(q_{R,*}\to0\), which PC6 verifies. Its bounded-bulk-profile lattice example is not a necessary hypothesis for this abstract conclusion. In contrast, the separate RP retained-mask theorem has its own profile, source and strength hypotheses; none is extended by PC14. Equality of the two tails does not prove that their common value is zero.

## 4. Original finite plane tests have identical noise covariance

Fix finitely many real tests \(g_1,\ldots,g_d\in C_c^\infty(\Omega)\). They are a positive distance inside \(\Omega\), so \(\zeta\) has a positive lower bound on their common compact support. For \(\alpha>0\), define actual functions of the original complete records
\[
\widehat T^G_R(g)=\frac R{\sqrt{V_R}}
\sum_zg(z/R)\frac{Y^G_{R,\alpha,z}}{\sqrt{\alpha q_{R,z}}},
\qquad
\widehat T^E_R(g)=\frac R{\sqrt{V_R}}
\sum_zg(z/R)\frac{B_z\sigma_{(0,z)}}{\pi_{R,z}}.
\tag{PC15}
\]
These are finite sums at each fixed scale. Terms off the support are zero, so no division by a zero profile is made. The second is the inverse-probability estimator of the true plane test; it is not a retained-mask statistic.

Conditional on all spins, both estimator errors are centered and have exactly the same covariance matrix
\[
D_{R,\alpha}^{ab}
=\frac{R^2\lambda_R^\zeta}{\alpha V_R}
\sum_z\frac{g_a(z/R)g_b(z/R)}{\zeta(z/R)}
=\frac{\tau_R}{\alpha R^2}\sum_z\frac{g_a(z/R)g_b(z/R)}{\zeta(z/R)}.
\tag{PC16}
\]
For erasure, independent flags make all cross-site terms vanish, and
\((1-\pi)/\pi=1/(\alpha q)\) exactly. In particular no additional diagonal spin variance or extra rational-strength correction occurs. In the Gaussian experiment the error is exactly Gaussian and independent of the spins. PC6 implies
\[
E\|\widehat{\mathbf T}^{,C}_R-\mathbf T_R\|^2
\le C_{\zeta,\mathbf g}/\alpha,
\qquad C\in\{G,E\},
\tag{PC17}
\]
uniformly on the original SQ tail and at every finite \(\alpha>0\).

On an already chosen bulk-law subsequence, put
\(M_{\mathbf g}^{ab}=\int_\Omega g_a(x)g_b(x)/\zeta(x)\,dx\).
By PC8 and Riemann sums, \(D_{R,\alpha}\to\tau_\zeta M_{\mathbf g}/\alpha\) for each fixed \(\alpha>0\).

**Theorem PC-C.** On that same subsequence, for either original channel and each fixed \(\alpha>0\),
\[
\left(\Phi_R,T_R,\widehat{\mathbf T}^{,C}_R\right)
\Rightarrow
\left(\Phi,T,\mathbf T+Z_{\alpha,\mathbf g}\right),
\quad
Z_{\alpha,\mathbf g}\sim N(0,\tau_\zeta M_{\mathbf g}/\alpha),
\tag{PC18}
\]
where the displayed Gaussian vector is independent of the entire limiting bulk and trace fields. No Gaussianity of \(\Phi\) or \(T\) is assumed.

Only the erasure noise needs a limit theorem. For a fixed real Cramer–Wold coefficient vector \(\theta\), write \(v=\sum_a\theta_ag_a\) and let
\(\xi_{R,z}=R V_R^{-1/2}v(z/R)\sigma_{(0,z)}(B_z/\pi_{R,z}-1)\).
Given all spins these are independent, centered variables. Their total variance is the deterministic scalar \(\theta^{\mathsf T}D_{R,\alpha}\theta\). Uniformly over every spin configuration,
\[
\max_z|\xi_{R,z}|
\le C_{\theta,\mathbf g,\zeta}\frac R{\sqrt{V_R}}(1+\lambda_R^\zeta/\alpha)
\le C_{\theta,\mathbf g,\zeta,\alpha}R^{-1/2}\longrightarrow0.
\tag{PC19}
\]
The last step uses \(\lambda_R^\zeta\le C\lambda_R/R\), \(V_R\ge cR^3\lambda_R\), and \(\lambda_R\le CR^2\), not a surface exponent. Thus the sum of conditional third absolute moments is at most PC19 times the bounded total variance and tends uniformly to zero. Taylor expansion of the conditional characteristic-function factors, or the elementary triangular-array Lindeberg proof, gives convergence to the claimed Gaussian characteristic function uniformly over spins. Multiplication by any bounded spin-measurable function preserves this error bound. Joint tightness with the already convergent bulk and trace fields then proves independence and PC18 for the complete fields and the fixed finite vector. Singular \(M_{\mathbf g}\) is allowed. There is no new field subsequence in this argument.

## 5. What finite-test posterior energies actually converge

Weak convergence in PC18 alone does not justify convergence of conditional expectations. In particular a real-valued finite lattice statistic can retain information in its exact small-scale values that is invisible under weak convergence. We therefore state a genuine smoothed coarsening.

Let \(N'\) be an independent standard Gaussian vector in \(\mathbb R^d\), and for fixed \(\epsilon>0\) set
\[
Z^C_R=\widehat{\mathbf T}^{,C}_R+\epsilon N'.
\tag{PC20}
\]
This is a randomized function of the original channel record. Appending independent \(N'\) does not increase its target-prediction energy. For
\(F_R=F(\Phi_R(f_1),\ldots,\Phi_R(f_m))\), fixed real Schwartz \(f_a\), and a globally Lipschitz real \(F\), write \(F_\infty=F(\Phi(f_1),\ldots,\Phi(f_m))\). QT and the retained bulk moment bounds give the required joint convergence and uniform fourth moments. Then
\[
\boxed{\quad
\|E[F_R\mid Z^C_R]\|_2^2\longrightarrow
\left\|E\left[F_\infty\mid
\mathbf T+N\big(0,\tau_\zeta M_{\mathbf g}/\alpha+\epsilon^2I\big)\right]\right\|_2^2,
\quad C\in\{G,E\}.
\quad}
\tag{PC21}
\]
The Gaussian vector in the limit is independent of \((\Phi,T)\). The two original channels thus have the same limiting fixed finite-test experiment after this explicit smoothing. This is not a theorem about sufficiency of those tests for the complete original record.

For a direct proof, first truncate the target so \(|F_R|\le L\). If \(W_R=\widehat{\mathbf T}^{,C}_R\) and \(\varphi_\epsilon\) is the nondegenerate Gaussian density, write
\(p_R(y)=E\varphi_\epsilon(y-W_R)\),
\(n_R(y)=E[F_R\varphi_\epsilon(y-W_R)]\).
PC18 gives pointwise convergence of both functions; the limit density is strictly positive. On compact sets they are uniformly bounded, and \(n_R^2/p_R\le L^2p_R\). The laws of \(W_R+\epsilon N'\) are tight, so the integrals of that upper bound outside large compact sets are uniformly small. Local dominated convergence and the tail bound prove convergence of \(\int n_R^2/p_R\), the posterior energy. Finally remove the target truncation: every observation field is an \(L^2\) contraction and
\[
|\|E[F\mid\mathcal O]\|_2^2-\|E[F^{(L)}\mid\mathcal O]\|_2^2|
\le\|F-F^{(L)}\|_2(\|F\|_2+\|F^{(L)}\|_2),
\tag{PC22}
\]
uniformly in the record. Uniform fourth moments make this error vanish uniformly. All \(R\)-limits precede changes of \(\alpha\), \(\epsilon\), or the finite test family.

## 6. The exact hard-to-trace excess and the remaining implication

Let \(\mathcal T_\Omega=\sigma(T(g):g\in C_c^\infty(\Omega))\). For the Gaussian profile this is the full trace field. In the compact-profile case it is precisely its restriction to \(\Omega\). For the above fixed macroscopic target put
\[
\overline H=\limsup_R P_H(R),\qquad
P_T=\|E[F_\infty\mid\mathcal T_\Omega]\|_2^2,
\qquad \mathfrak X=\overline H-P_T.
\tag{PC23}
\]
These are finite, and \(\mathfrak X\ge0\). In fact, with \(h_R=E[F_R\mid\mathcal H_R]\),
\[
\boxed{\quad
\mathfrak X=
\inf_{d,\,\mathbf g,\,\psi}
\limsup_R\|h_R-\psi(T_R(g_1),\ldots,T_R(g_d))\|_2^2,
\quad}
\tag{PC24}
\]
where the \(g_a\) are fixed members of \(C_c^\infty(\Omega)\), and \(\psi\) is a fixed bounded globally Lipschitz real function on \(\mathbb R^d\). The infimum is outside the \(R\)-limsup; the tests and their complexity do not depend on the lattice scale.

To verify this identity, \(\psi(\mathbf T_R)\) is \(\mathcal H_R\)-measurable, so
\[
\|h_R-\psi(\mathbf T_R)\|_2^2
=P_H(R)-2E[F_R\psi(\mathbf T_R)]+E[\psi(\mathbf T_R)^2].
\tag{PC25}
\]
Joint convergence and uniform integrability pass the last two terms to their limiting counterparts. Bounded Lipschitz functions of finitely many tests are dense in \(L^2(\mathcal T_\Omega)\): take a countable determining family of smooth compact tests, use increasing conditional projections, and then approximate under each finite-dimensional probability law. Taking the infimum in the resulting exact limsup formula proves PC24. The same variational trials give \(\liminf_R P_H(R)\ge P_T\), so the right side is nonnegative. Consequently \(\mathfrak X=0\) is equivalent to \(P_H(R)\to P_T\), and also to approximation of the actual hard predictors by fixed finite smooth trace functions in the stated limsup sense.

For either original channel, PC17 gives a useful finite-scale inequality for every such fixed trial:
\[
\sqrt{\Delta_C(R,\alpha)}
\le\|h_R-\psi(\mathbf T_R)\|_2
+\operatorname{Lip}(\psi)\sqrt{C_{\zeta,\mathbf g}/\alpha}.
\tag{PC26}
\]
Indeed \(E[F_R\mid Y^C]=E[h_R\mid Y^C]\). Its residual norm is at most the risk of the actual channel predictor \(\psi(\widehat{\mathbf T}^{,C}_R)\); the triangle inequality and PC17 prove PC26. No artificial smoothing, Gaussianity of the field, or small-strength restriction is needed for this bound.

Taking the limits in their declared order and using PC24 proves
\[
\boxed{\qquad 0\le\mathcal D_G=\mathcal D_E\le\mathfrak X.
\qquad}
\tag{PC27}
\]
Separately the complete channel energies obey
\(\lim_{\alpha\to\infty}\liminf_R P_C(R,\alpha)\ge P_T\).
For a direct proof, use the actual channel trial \(\psi(\widehat{\mathbf T}^{\,C}_R)\) in the variational formula for \(P_C\): PC17 and Cauchy--Schwarz compare its value with \(2E[F_R\psi(\mathbf T_R)]-E[\psi(\mathbf T_R)^2]\) with error \(O_\psi(\alpha^{-1/2})\), uniformly in \(R\); take the \(R\)-liminf, then \(\alpha\to\infty\), then the supremum over fixed trials. This lower bound also follows from the operational finite-test experiments PC21, by first increasing \(\alpha\), then removing the smoothing, then exhausting a determining family. Fixed Lipschitz trials suffice to justify the removal of a vanishing Gaussian perturbation; no continuity of an arbitrary conditional mean is presumed.

PC24–PC27 isolate one sufficient lattice input: prove \(\mathfrak X=0\) for the required half-space macroscopic targets under the actual hard plane law. Alternatively, a complete-record upper bound showing
\[
\lim_{\alpha\to\infty}\limsup_R P_C(R,\alpha)\le P_T
\tag{PC28}
\]
would, together with the proved reverse inequality, identify the common tail exactly as \(\mathfrak X\). Under PC28 the two iterated lower/upper channel energies meet at \(P_T\); squeezing \(P_H-P_C\) proves the equality. PC28 is not an input proved here. In particular PC27 cannot be inverted to deduce trace sufficiency merely from vanishing hard/channel gap: a complete channel could still retain additional information not represented by the limiting trace.

## 7. A real microscopic failure of the exchanged order

The finite-energy constant also gives a positive obstruction when the target resolves individual spins. This is in the actual critical lattice state and uses the original natural plane channels, rather than a finite graph with altered couplings. It is explicitly outside the fixed normalized macroscopic target class of §5–6.

For any observed site \(i=(0,z)\), condition further on all spins except \(\sigma_i\). Its exact Gibbs prior mean is
\(m_i=\tanh(\beta_c\sum_{j\sim i}\sigma_j)\), so \(1-m_i^2\ge\nu\). Every other-site channel is then independent of \(\sigma_i\); only the original channel at \(i\) remains. More conditioning can only lower averaged posterior variance. The biased binary formula in CS7 gives \(v_s(m)/(1-m^2)\ge k(s)\). Therefore
\[
\boxed{\quad
E\operatorname{Var}(\sigma_i\mid Y^G_{R,\alpha})\ge\nu k(\alpha q_{R,z}),
\qquad
E\operatorname{Var}(\sigma_i\mid Y^E_{R,\alpha})\ge\frac{\nu}{1+\alpha q_{R,z}}.
\quad}
\tag{PC29}
\]
The erasure identity conditions on its independent success flag; a failure leaves the binary Gibbs prior unchanged. These inequalities remain valid with the complete countable plane records. The extra full-spin conditioning is evaluated by the original single-site Gibbs specification, not by an assertion that a general spin-dependent background falls under the CS hybrid theorem.

Take the Gaussian profile and the microscopic target \(F_R=\sigma_0\). The hard record includes it, so \(P_H(R)=1\) and its gap equals its posterior variance. Since \(q_{R,0}\to0\), PC29 proves
\[
\lim_{M\to\infty}\liminf_R\Delta_C(R,M;\sigma_0)\ge\nu>0,
\quad\hbox{whereas}\quad
\lim_R\lim_{\alpha\to\infty}\Delta_C(R,\alpha;\sigma_0)=0,
\qquad C\in\{G,E\}.
\tag{PC30}
\]
At each fixed \(R\), the single coordinate at the origin itself reconstructs the spin as its precision tends to infinity, proving the second equality. Thus the two orders genuinely disagree already in the prescribed critical model for this microscopic target. CS's arbitrary-square-integrable-target comparison cannot be strengthened to a zero-tail assertion for all such targets. This is not a counterexample to recovery of the normalized Schwartz-field observables in the original research problem.

There is also an extensive version. For any finite nonempty \(B_R\subset I_R\), the mean per-spin posterior variance is at least \(\nu k(\alpha q_{R,*})\) for Gaussian, and at least \(\nu/(1+\alpha q_{R,*})\) for erasure. In particular a fixed positive macroscopic plane patch has \(\Theta(R^2)\) spins whose average risk stays at least \(\nu\) in the scale-first, then strength limit, even while every fixed smooth test has the \(O(1/\alpha)\) error in PC17.

For a complementary entropy statement let \(\eta=(1-\tanh(6\beta_c))/2\), and \(h(\eta)=-\eta\log\eta-(1-\eta)\log(1-\eta)>0\), using natural logarithms. The chain rule for any finite \(B_R\), followed in each term by conditioning on all remaining spins, gives
\[
\frac1{|B_R|}H(\sigma_{B_R}\mid Y^G_{R,\alpha})
\ge h(\eta)-\tfrac12\alpha q_{R,*},
\qquad
\frac1{|B_R|}H(\sigma_{B_R}\mid Y^E_{R,\alpha})
\ge\frac{h(\eta)}{1+\alpha q_{R,*}}.
\tag{PC31}
\]
For the Gaussian term, the conditional binary prior entropy is at least \(h(\eta)\), while its mutual information through precision \(s\) is at most \(s/2\): averaging the Gaussian likelihood relative entropy to a standard normal gives \(s/2\), and subtracting the output relative entropy can only decrease it. For erasure the entropy is exactly multiplied by its failure probability once the other spins are given. A negative Gaussian lower bound is simply uninformative. At fixed \(\alpha\) and then in the large-strength limit after \(R\), both normalized entropy lower bounds stay at least \(h(\eta)\). This rules out recovering the complete microscopic spin record in an entropy or average per-spin sense; it does not obstruct the target-specific approximation in PC24.

## 8. Failed bounds and what these results leave open

The deterministic HG/CS positive envelope has not acquired a scale-uniform budget merely by changing the plane calibration. For a target with coefficient envelope \(b_x\le B w_R(x)/\sqrt{V_R}\), its single-site free-exterior influence is at most \(C_i\le B\lambda_R/\sqrt{V_R}\). On a positive bounded plane patch of \(O(R^2)\) sites, this gives \(\sum C_i^2\le CB^2\lambda_R/R\). The natural inverse precision is of order \(\lambda_R^\zeta\), so the displayed inverse-precision sum is bounded only by
\[
C B^2\lambda_R^2/R^2,
\tag{PC32}
\]
and the corresponding coarse prior covariance form has the same upper scale. A growing upper bound is not proof that the actual budget grows. When the patch is only part of a whole hard plane, the supplementary-reveal remainder HG20 also remains and cannot be deleted.

For the full Gaussian plane the specific HG inverse-precision envelope actually is infinite at each fixed \(R\), provided the positive exterior target has one nonzero coefficient. In the free induced exterior graph together with one plane site \(z\), a nearest-neighbor path to that coefficient inside one adjacent half-space gives \(c_z\ge b_x(\tanh\beta_c)^{C_R+|z|_1}\). Dividing its square by \(q_{R,z}=e^{-|z|^2/(2R^2)}/\lambda_R^\zeta\) makes the summands tend to infinity along the plane. This is the same credited HG19 mechanism with the natural plane prefactor; it is not a divergence claim about the actual gap. The original finite spectral expression cannot be passed through this divergence without a separate definition and bound for its comparison variable.

A further warning for a proposed direct transfer of bulk likelihood methods is that QT's currently available bounds give
\[
\operatorname{tr}\!\left[(\operatorname{diag}\sqrt q\,G^{pl}\operatorname{diag}\sqrt q)^2\right]
=\sum_{z,w}q_zq_wG((0,z-w))^2\le C_\zeta R
\tag{PC33}
\]
for compact \(\zeta\). Indeed the squared near-distance envelope is \(C\lambda_R^2R^{-3}(1+r)^{-3}\), summable on the two-dimensional lattice, while the bounded-diameter farther shells obey the compatible bound. There are \(O(R^2)\) first points and \((\lambda_R^\zeta)^{-2}\asymp R^2/\lambda_R^2\). The diagonal alone is \(\sum q_z^2\asymp R^2/(\lambda_R^\zeta)^2\). These facts do not decide the actual limit of PC33, but they explain why small maximum site precision and bounded operator norm do not by themselves provide every high-dimensional likelihood budget. No claim is made to have freshly audited the full upstream RP/MP proof chain in this note.

The proved finite-test Gaussian perturbation in PC18–PC21, the hard excess PC24, and the genuine microscopic obstruction PC30 should be kept distinct. None establishes the missing bound \(\mathfrak X=0\), the complete-record upper estimate PC28, conditional independence of the two limiting half-fields given the trace, a positive scale-independent Binder defect, or the original unique non-Gaussian Möbius-covariant full scaling limit. In particular finite-energy microscopic nonrecovery cannot be used as a counterexample to the macroscopic target criterion, and finite-test weak convergence cannot be promoted to complete experiment convergence.

## Sources, scope and validation

The fresh immutable sources are the 3.3.3 [CS main](https://github.com/TheorySwampland/ising-model/blob/46affa8c776e616f28826c13a76d91343ebafb77/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/finite-energy-channel-sandwich.md), its [complete review](https://github.com/TheorySwampland/ising-model/blob/46affa8c776e616f28826c13a76d91343ebafb77/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-finite-energy-channel-sandwich.md), the [HG main](https://github.com/TheorySwampland/ising-model/blob/46affa8c776e616f28826c13a76d91343ebafb77/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/hard-versus-gaussian-exterior-energy.md), and its [complete review](https://github.com/TheorySwampland/ising-model/blob/46affa8c776e616f28826c13a76d91343ebafb77/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-hard-versus-gaussian-exterior-energy.md). All four bodies, including adoption banners, were read in full and freshly rehashed. This is not a new full audit of every ancestor cited inside those reviews. CS6–CS13 and HG's actual conditional-law restrictions were independently reconstructed before the new deductions above.

QT and its complete review were read in full from the unchanged published local bytes and checked against the same fixed remote tree. Their established covariance envelopes, same-sequence trace identification and fixed moment bounds are inputs; their primary spectral, MMS, infrared and DSS ancestors were not freshly reread in this subtask. The finite binary entropy and conditioning inequalities used here were derived in the text. No Gibbs spectral gap, critical mixing theorem, unproved surface exponent, or claimed continuum Markov property is imported.

Validation is analytic. No numerical simulation is used as evidence for an asymptotic limit or an information inequality. Source and new-file identity checks use standard-library digests through uv run. The complete original problem and root AGENTS.md were read; AGENTS2.md was not read. Only this new unit file and scratch provenance are written; publication and review adoption are left to the coordinating root.
